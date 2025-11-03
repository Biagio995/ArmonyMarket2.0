<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use App\Models\Article;

class ChatBotController extends Controller
{
    /**
     * Proxy chat messages to the chatbot API (Python FastAPI service).
     * Expects JSON: { prompt: string, session_id?: string }
     */
    public function message(Request $request)
    {
        $data = $request->validate([
            'prompt' => 'required|string',
            'session_id' => 'nullable|string'
        ]);

        $apiUrl = config('services.chatbot.url') ?? env('CHATBOT_API_URL', 'http://127.0.0.1:8000/chatbot/message');

        // Try to find relevant products in our catalog using Laravel Scout if available,
        // otherwise fall back to a simple LIKE search on title/description.
        $query = $data['prompt'];
        $found = collect();
        try {
            // Use Scout search if configured
            $found = Article::search($query)->take(5)->get();
        } catch (\Throwable $e) {
            // Fallback
            $found = Article::where('title', 'LIKE', "%{$query}%")
                ->orWhere('description', 'LIKE', "%{$query}%")
                ->take(5)
                ->get();
        }

        $session_id = $data['session_id'] ?? 'default';

        if ($found->isEmpty()) {
            // No matching products — reply immediately apologizing and informing unavailability
            $msg = "Mi dispiace, non abbiamo disponibile il prodotto che stai cercando. Posso aiutarti a cercare alternative o filtrare per categoria?";
            return response()->json(['response' => $msg, 'session_id' => $session_id]);
        }

        // Build a compact context from the matched articles to provide to the chatbot
        $contextLines = [];
        foreach ($found as $article) {
            $title = $article->title ?? '';
            $price = isset($article->price) ? (string)$article->price : 'N/A';
            $desc = isset($article->description) ? substr($article->description, 0, 300) : '';
            $url = url('/article/' . $article->id);
            $contextLines[] = "- Title: {$title}\n  Price: {$price}\n  Description: {$desc}\n  URL: {$url}";
        }
        $context = implode("\n\n", $contextLines);

        // Instruct the model to only use the provided catalog and apologize if not matching
        $system_instruction = "You are ArmonyMarket assistant. Only use the provided catalog items below to answer the user's question. "
            . "If the user's request does not match any of these items or the item is not available, apologize and state that the product is not available in our catalog.";

        $payload = [
            'prompt' => $data['prompt'],
            'session_id' => $session_id,
            'context' => $context,
            'system_instruction' => $system_instruction,
        ];

        try {
            $resp = Http::post($apiUrl, $payload);
            return response()->json($resp->json(), $resp->status());
        } catch (\Exception $e) {
            return response()->json(['error' => 'Chatbot service unavailable', 'detail' => $e->getMessage()], 503);
        }
    }
}

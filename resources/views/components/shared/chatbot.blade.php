<div id="armony-chatbot" class="armony-chatbot chatbot-container p-3">
    <div id="chatbot-toggle" class="chatbot-toggle shadow rounded-circle bg-primary text-white d-flex align-items-center justify-content-center" style="width:56px;height:56px;cursor:pointer">
        <i class="fas fa-comment"></i>
    </div>

    <div id="chatbot-window" class="chatbot-window shadow rounded" style="display:none; width:320px; height:420px; background:white;">
        <div class="p-2 border-bottom d-flex justify-content-between align-items-center">
            <strong>ArmonyBot</strong>
            <button id="chatbot-close" class="btn btn-sm">✕</button>
        </div>
        <div id="chatbot-messages" class="p-2" style="height:320px; overflow:auto;"></div>
        <div class="p-2 border-top d-flex">
            <input id="chatbot-input" class="form-control me-2" placeholder="{{ __('ui.write_message') }}" />
            <button id="chatbot-send" class="btn btn-primary">{{ __('ui.send') }}</button>
        </div>
    </div>
</div>


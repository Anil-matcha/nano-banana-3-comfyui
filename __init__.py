"""Nano Banana Pro nodes backed by Muapi's asynchronous image API."""

from .nano_banana_nodes import NanoBananaApiKey, NanoBananaProGenerate, NanoBananaProEdit

NODE_CLASS_MAPPINGS = {
    "NanoBananaApiKey": NanoBananaApiKey,
    "NanoBananaProGenerate": NanoBananaProGenerate,
    "NanoBananaProEdit": NanoBananaProEdit,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "NanoBananaApiKey": "Nano Banana API Key",
    "NanoBananaProGenerate": "Nano Banana Pro Generate",
    "NanoBananaProEdit": "Nano Banana Pro Edit",
}

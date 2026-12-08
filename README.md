# Nano Banana ComfyUI Nodes for Muapi

ComfyUI custom nodes for image generation and editing through [Muapi](https://muapi.ai)'s currently available Nano Banana Pro routes. The Nano Banana 3 landing page is a watchlist: Nano Banana 3 is unconfirmed, has no Muapi endpoint, and is not called by these nodes. This pack uses `nano-banana-pro` and `nano-banana-pro-edit` until a Nano Banana 3 route and schema are confirmed.

## Related Projects

- [Nano Banana 3 API watchlist](https://muapi.ai/nano-banana-3) — current status and confirmed availability.
- [Nano Banana API](https://muapi.ai/nano-banana-api) — available Nano Banana models and API details.
- [Nano Banana 3 API examples](https://github.com/Anil-matcha/Nano-Banana-3-API) — Python, JavaScript, and cURL examples for the live Pro routes.
- [Nano Banana MCP](https://github.com/Anil-matcha/nano-banana-3-mcp) — call the same generation and edit routes from MCP clients.
- [Nano Banana n8n nodes](https://github.com/Anil-matcha/nano-banana-3-n8n) — automate the same routes in n8n.
- [Muapi ComfyUI integration](https://github.com/SamurAIGPT/muapi-comfyui) — the full multi-model custom node pack.

## Included nodes

| Node | What it does |
| --- | --- |
| Nano Banana API Key | Provides a Muapi API key to the generation nodes. |
| Nano Banana Pro Generate | Submits a text-to-image request, waits for completion, and returns an `IMAGE`, output URL, and request ID. |
| Nano Banana Pro Edit | Uploads a connected ComfyUI `IMAGE`, submits an edit, waits for completion, and returns the edited `IMAGE`, output URL, and request ID. |

The nodes call Muapi's asynchronous API and poll until the request completes. Generation and editing can spend Muapi credits.

## Install

Copy this repository into ComfyUI's custom nodes directory and install its dependencies using the same Python environment as ComfyUI:

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/Anil-matcha/nano-banana-3-comfyui.git
python -m pip install -r nano-banana-3-comfyui/requirements.txt
```

Restart ComfyUI. Import a sample graph from `workflows/` with **File → Load**.

## API key

Connect **Nano Banana API Key** to either generation node. You can also set `MUAPI_API_KEY` in the ComfyUI process environment or configure the Muapi CLI. The node's key input takes precedence over the environment variable.

Create a key at [muapi.ai/access-keys](https://muapi.ai/access-keys). Do not save a real key into a workflow you plan to share.

## Workflows

- `workflows/NanoBananaPro_TextToImage.json` — prompt → generated image → Preview Image.
- `workflows/NanoBananaPro_ImageEdit.json` — Load Image + edit prompt → edited image → Preview Image.

The edit node uploads its connected image to Muapi's file upload endpoint before submitting the edit, so a separate public image host is not required.

## API contract

| Operation | Route | Request fields |
| --- | --- | --- |
| Generate | `POST /api/v1/nano-banana-pro` | `prompt`, `aspect_ratio`, `resolution` |
| Edit | `POST /api/v1/nano-banana-pro-edit` | `prompt`, `images_list`, `aspect_ratio`, `resolution` |
| Upload a connected image | `POST /api/v1/upload_file` | multipart `file` |
| Poll a task | `GET /api/v1/predictions/{request_id}/result` | — |

The documented aspect ratios are `1:1`, `3:4`, `4:3`, `9:16`, `16:9`, `3:2`, `2:3`, `5:4`, `4:5`, and `21:9`. Resolutions are `1k`, `2k`, and `4k`. Check the [Nano Banana API page](https://muapi.ai/nano-banana-api) for current availability and pricing.

## Requirements

Python 3.9+, `requests`, `Pillow`, `numpy`, and ComfyUI's installed PyTorch runtime.

## License

MIT

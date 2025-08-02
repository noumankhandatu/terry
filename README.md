# JSON to Prompt Node for ComfyUI

This custom node for ComfyUI converts structured JSON input into a stylized prompt string for AI workflows like W-A-N 2.2 or AnimateDiff.

## 📦 Installation

Clone or extract this into your `ComfyUI/custom_nodes/` directory:

```bash
git clone https://github.com/YOUR_USERNAME/comfyui-json-to-prompt-node.git
```

Or just copy the folder and restart ComfyUI.

## 🧠 Example Input

```json
{
  "scene": "neon-lit street",
  "time": "night",
  "characters": [
    {
      "role": "cyberpunk girl",
      "action": "riding a bike",
      "clothing": "holographic jacket",
      "expression": "focused"
    }
  ]
}
```

## 🎨 Output Prompt (Style: Cinematic)

```
cyberpunk girl riding a bike wearing holographic jacket, focused at a neon-lit street during night, cinematic lighting, 4k, trending on ArtStation
```

## 🎛 Style Options
- Cinematic
- Anime
- Realistic
- Minimal
- Artistic

## 🔖 License

MIT License

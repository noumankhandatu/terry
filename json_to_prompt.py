import json

class JSONToPromptNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "json_text": ("STRING", {"multiline": True}),
                "style": (
                    ["cinematic", "anime", "realistic", "minimal", "artistic"],
                    {"default": "cinematic"}
                )
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "convert"
    CATEGORY = "Custom"

    def convert(self, json_text, style):
        try:
            data = json.loads(json_text)
        except json.JSONDecodeError:
            return ("Invalid JSON",)

        scene = data.get("scene", "location")
        time = data.get("time", "daytime")
        characters = data.get("characters", [])

        character_descriptions = []
        for c in characters:
            role = c.get("role", "person")
            action = c.get("action", "standing")
            clothing = c.get("clothing", "")
            expression = c.get("expression", "")
            description = f"{role} {action} wearing {clothing}, {expression}"
            character_descriptions.append(description.strip())

        character_prompt = ", ".join(character_descriptions)

        style_tags = {
            "cinematic": "cinematic lighting, 4k, trending on ArtStation",
            "anime": "anime style, colorful, sharp lines",
            "realistic": "hyper realistic, photo quality, studio lighting",
            "minimal": "minimalist, soft shadows, clean background",
            "artistic": "digital art, brush texture, concept art"
        }

        prompt = f"{character_prompt} at a {scene} during {time}, {style_tags.get(style, '')}"
        return (prompt,)

NODE_CLASS_MAPPINGS = {
    "JSONToPrompt": JSONToPromptNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "JSONToPrompt": "JSON → Prompt"
}

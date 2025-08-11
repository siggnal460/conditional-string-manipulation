import re
import random

class ConditionalConcatenate:
    """Conditionally add a string at the beginning or end of a another string if there is a given regex match."""
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("output_prompt",)
    FUNCTION = "conditional_concatenate"
    CATEGORY = "utils/string"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_prompt": ("STRING", {"forceInput": True}),
                "string_to_add": ("STRING", {"multiline": True, "placeholder": "String to add to the prompt if the match is TRUE"}),
                "regex": ("STRING",),
                "delimiter": ("STRING", {"default": ", "}),
                "operation": (["append", "prepend"],),
                "random_line": ("BOOLEAN", {"default": False, "label_on": "Picking a random line", "label_off": "Processing all lines"}),
                "seed": ("INT", {"default": 0,},),
            },
        }

    def conditional_concatenate(self, string_to_add: str, input_prompt: str, delimiter: str, regex: str, operation: str, random_line: bool, seed: int) -> tuple[str]:
        match = re.search(regex, input_prompt)

        if match and random_line:
            string_to_add = self.pick_random_line(seed, string_to_add)

        if match and operation == "append":
            output_prompt = input_prompt + delimiter + string_to_add
        elif match and operation == "prepend":
            output_prompt = string_to_add + delimiter + input_prompt
            output_prompt = output_prompt = output_prompt.rstrip("\n")
        else:
            output_prompt = input_prompt

        return (output_prompt,)

    def pick_random_line(self, seed: int, string_to_add: str) -> str:
        """Returns a random line from a given string."""
        random.seed(seed)
        lines = string_to_add.splitlines()
        return random.choice(lines)

class ConditionalRemoval:
    """Conditionally remove a string from an input if there is a regex match."""
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("output_prompt",)
    FUNCTION = "conditional_removal"
    CATEGORY = "utils/string"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_prompt": ("STRING", {"forceInput": True}),
                "strings_to_remove": ("STRING", {"multiline": True, "placeholder": "Strings to remove from the prompt if the match is TRUE (separated by newlines)"}),
                "regex": ("STRING",),
                "strip_commas": ("BOOLEAN", {"default": True, "label_on": "Removing commas", "label_off": "Keeping commas"}),
            },
        }

    def conditional_removal(self, strings_to_remove: str, input_prompt: str, regex: str, strip_commas: bool) -> tuple[str]:
        match = re.search(regex, input_prompt)
        lines = strings_to_remove.splitlines()
        output_prompt = input_prompt

        if match and strip_commas:
            parts = [part.strip() for part in output_prompt.split(',')]
            for line in lines:
                parts = [part for part in parts if part != line]
                output_prompt = ', '.join(parts)
        elif match:
            for line in lines:
                output_prompt = output_prompt.replace(line, "")

        return (output_prompt,)

NODE_CLASS_MAPPINGS = {
      "ConditionalConcatenate": ConditionalConcatenate,
      "ConditionalRemoval": ConditionalRemoval,
}

NODE_DISPLAY_NAME_MAPPINGS = {
      "ConditionalConcatenate": "Conditional Concatenate",
      "ConditionalRemoval": "Conditional Removal",
}

import requests
import os


class ImageGenerator:

    def __init__(self, api_key):
        self.api_key = api_key

    def generate(self, prompt, negative_prompt=""):

        response = requests.post(
            "https://api.stability.ai/v2beta/stable-image/generate/core",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Accept": "image/*"
            },
            files={"none": ""},
            data={
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "output_format": "png"
            }
        )

        if response.status_code == 200:
            return response.content

        raise Exception(response.text)

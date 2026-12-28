import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

IMAGE_MODEL = os.getenv("IMAGE_MODEL") or "gemini-2.5-flash-image"


def generate_image(description, output_path="generated.png"):
    response = client.models.generate_content(
        model=IMAGE_MODEL,
        contents=description,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
        ),
    )

    if not response.candidates:
        print("No response from the model.")
        return False

    saved = False
    for part in response.candidates[0].content.parts:
        if part.text:
            print("AI:", part.text)
        elif part.inline_data:
            with open(output_path, "wb") as f:
                f.write(part.inline_data.data)
            saved = True

    if saved:
        print(f"Image saved to {output_path}")
    else:
        print("The model did not return an image.")
    return saved


def main():
    print("Image Generator")
    print("Describe the image you want. Type /exit to quit.")

    count = 1
    while True:
        description = input("\nDescribe image: ").strip()

        if description.lower() == "/exit":
            break
        if not description:
            continue

        try:
            generate_image(description, output_path=f"generated_{count}.png")
            count += 1
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
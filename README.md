# 🎨 AI Image Studio

## Overview
AI Image Studio is an AI-powered web application that generates images from text prompts using the Stability AI API. Built with Python and Streamlit, it provides an interactive interface for creating, managing, and exploring AI-generated images.

## Features
- **Text-to-Image Generation:** Generate images using natural language prompts.
- **Multiple Art Styles:** Choose different artistic styles.
- **Negative Prompts:** Exclude unwanted elements from generated images.
- **Image Gallery:** View and manage previously generated images.
- **Image Download:** Download generated images.
- **Prompt History:** Track previously used prompts and settings.
- **Dashboard:** Monitor total generated images and storage usage.
- **Local Storage:** Save generated images locally.

## Tech Stack
- Python
- Streamlit
- Stability AI API
- Pillow
- Python-dotenv

## Project Structure
```text
AI-Image-Studio/
│
├── app.py
├── src/
│   ├── image_generator.py
│   ├── prompt_templates.py
│   ├── gallery.py
│   ├── history.py
│   ├── stats.py
│   └── utils.py
│
├── generated_images/
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd AI-Image-Studio
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your API key in a `.env` file:
```env
STABILITY_API_KEY=your_api_key
```

4. Run the application:
```bash
streamlit run app.py
```

## Usage
1. Open the application in your browser.
2. Enter a text prompt describing the image.
3. Select an artistic style.
4. Add a negative prompt if required.
5. Click **Generate Image**.
6. View, download, and manage generated images.
7. Explore prompt history and dashboard statistics.

## Future Enhancements
- Support for additional AI image generation models.
- Advanced image customization.
- Cloud-based image storage.
- User authentication and image management.

## 👩‍💻 Author

Naru Venkata Kavya

GitHub: https://github.com/narukavya

Developed as an AI-powered image generation project using Python and Generative AI.

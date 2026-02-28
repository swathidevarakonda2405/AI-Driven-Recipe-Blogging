# Flavour Fusion 🍳

**AI-Driven Recipe Blogging for Professional Foodies**

An intelligent recipe blog post generator powered by Google Gemini 3 Flash, built with Streamlit.

## Features

- 🤖 **AI-Powered Content Generation**: Uses Google Gemini 3 Flash to create professional, SEO-optimized recipe blog posts
- 📝 **Customizable Length**: Choose target word count (300-2000 words)
- 💾 **Download as Markdown**: Export generated recipes as `.md` files
- 😄 **Programmer Humor**: Enjoy fun jokes while your content is being generated
- 🎨 **Beautiful UI**: Modern, professional interface with custom styling
- ⚡ **Fast Generation**: Real-time blog post creation

## Prerequisites

- **Python 3.8+**
- **Google Generative AI API Key** ([Get one here](https://makersuite.google.com/app/apikey))

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Chiru534/AI-Driven-Recipe-Blogging.git
   cd AI-Driven-Recipe-Blogging
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env.local` file in the project root
   - Add your Google API key:
     ```
     API_KEY=your_google_api_key_here
     ```

## Running the Application

Start the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## How to Use

1. **Enter a Recipe Topic**: Type in the recipe you want to create (e.g., "Gluten-Free Sourdough Bread")
2. **Select Target Word Count**: Choose from 300 to 2000 words
3. **Generate**: Click "👨‍🍳 Start Cooking Content" button
4. **Download**: Once generated, download your blog post as a Markdown file

## Technologies Used

- **Frontend**: [Streamlit](https://streamlit.io/) - Python web framework
- **AI Engine**: [Google Generative AI](https://ai.google.dev/) - Gemini 3 Flash
- **Language**: Python 3.8+

## Project Structure

```
flavour-fusion/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.local            # Environment variables (create this)
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Environment Variables

### Required
- `API_KEY`: Your Google Generative AI API key

## API Configuration

The app uses the following Gemini model:
- **Model**: `gemini-3-flash-preview`
- **Temperature**: 0.8
- **Top P**: 0.95

## Generated Blog Post Includes

1. Catchy title
2. Engaging introduction about the dish's origin
3. Detailed ingredients list with precise measurements
4. Step-by-step cooking instructions
5. Professional pro-tips
6. Serving suggestions and concluding remarks

## Customization

### Change the System Instruction
Edit the `SYSTEM_INSTRUCTION` variable in `app.py` to modify how the AI generates recipes.

### Add More Programmer Jokes
Add jokes to the `PROGRAMMER_JOKES` list to expand the humor selection.

### Customize Styling
Modify the CSS in the `st.markdown()` call with custom styles under the `<style>` tag.

## Troubleshooting

### "API Key missing" Error
- Ensure your `API_KEY` environment variable is set correctly
- Check that `.env.local` exists in the project root

### Generation Fails
- Verify your Google API key is valid and has the Generative AI API enabled
- Check your internet connection
- Ensure you have remaining API quota

### Streamlit Not Found
```bash
pip install --upgrade streamlit
```

## Contributing

Feel free to fork, create feature branches, and submit pull requests!

## License

MIT License - feel free to use this project for personal and commercial purposes.

## Author

Created by Chiru534 | [GitHub Profile](https://github.com/Chiru534)

## Support

For issues and questions, visit the [GitHub Issues](https://github.com/Chiru534/AI-Driven-Recipe-Blogging/issues) page.

---

**Happy cooking and blogging! 👨‍🍳📝**

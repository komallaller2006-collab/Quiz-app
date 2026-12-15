# Quiz App

A simple, interactive quiz web application built with **Flask**. Answer multiple-choice questions, get instant scoring, and see your results at the end.

## Features

- Multiple-choice questions served one at a time
- Instant score calculation and final results page
- Clean, responsive interface (HTML/CSS)
- Easy to extend: add or edit questions without touching the core logic
- Lightweight: runs locally with just Python and Flask

## Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML, CSS, Jinja2 templates (and JavaScript, if used)
- **Data:** Questions stored in a Python list / JSON file / database *(update to match your setup)*

## Project Structure

```
quiz-app/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── templates/          # Jinja2 HTML templates
│   ├── index.html
│   ├── quiz.html
│   └── result.html
├── static/             # CSS, JavaScript, images
│   └── style.css
└── README.md
```

> Adjust this tree to match your actual files.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/quiz-app.git
   cd quiz-app
   ```

2. **Create and activate a virtual environment** (recommended)

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   If you don't have a `requirements.txt` yet, run `pip install flask` and then `pip freeze > requirements.txt`.

4. **Run the app**

   ```bash
   python app.py
   ```

   Or using the Flask CLI:

   ```bash
   flask run
   ```

5. **Open in your browser**

   Visit [http://127.0.0.1:5000](http://127.0.0.1:5000)

## How to Use

1. Open the home page and click **Start Quiz**.
2. Select an answer for each question and move to the next one.
3. After the last question, view your score and results.
4. Restart the quiz to try again.

## Adding Your Own Questions

Questions are defined in `app.py` (or your questions file) in this format:

```python
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    # Add more questions here
]
```

Add new dictionaries to the list, restart the app, and they'll appear in the quiz.

## Configuration

| Setting      | Description                          | Default |
|--------------|--------------------------------------|---------|
| `SECRET_KEY` | Used for sessions; change in production | `dev`   |
| `DEBUG`      | Enables debug mode and auto-reload   | `True` (dev only) |

For production, set a strong secret key through an environment variable and turn debug mode off.

## Roadmap

- [ ] User accounts and score history
- [ ] Question categories and difficulty levels
- [ ] Timer for each question
- [ ] Leaderboard
- [ ] Admin panel to manage questions

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)

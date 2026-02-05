# 🧠 Personality Prediction Through Resume Analysis

A machine learning-powered desktop application that predicts personality types based on user input and resume analysis. Built with Python, Tkinter, and scikit-learn.

## Features

✨ **Core Features:**
- 📊 **Personality Prediction**: Predict personality type using the Big Five personality traits model
- 📈 **Machine Learning**: Trained logistic regression model for accurate predictions
- 📄 **Resume Parsing**: Extract key information from resumes (PDF, DOCX formats)
- 🎨 **Modern GUI**: Clean, user-friendly Tkinter interface
- 📱 **Responsive Design**: Full-screen scrollable results window with mouse wheel support

## Tech Stack

- **Language**: Python 3.9
- **GUI Framework**: Tkinter
- **ML Library**: scikit-learn (Logistic Regression)
- **Data Processing**: pandas, numpy
- **Resume Parsing**: pyresparser, pdfminer, python-docx
- **NLP**: spaCy (for text processing)

## Installation

### Prerequisites
- Python 3.9+ installed
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/Predict-Personality-Through-Resume-Analysis.git
cd Predict-Personality-Through-Resume-Analysis
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv predict_env
predict_env\Scripts\activate

# macOS/Linux
python3 -m venv predict_env
source predict_env/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

## Running the Application

### From Source Code
```bash
# Activate virtual environment
predict_env\Scripts\activate  # Windows

# Run the application
python main.py
```

### From Standalone Executable (Windows)
1. Download `Personality Predictor.exe` from the [Releases](https://github.com/yourusername/releases) page
2. Double-click the `.exe` file to run
3. No Python installation required!

## How to Use

1. **Launch** the application (`python main.py` or run the `.exe`)
2. **Click "Start Prediction"** on the welcome screen
3. **Fill in the form:**
   - Enter your name
   - Enter your age
   - Select your gender
   - (Optional) Upload your resume
   - Rate yourself on 5 personality traits (1-10 scale):
     - 🌟 **Openness**: Enjoy new experiences and learning
     - ✓ **Conscientiousness**: Work thoroughly and methodically
     - 🎤 **Extraversion**: Social interaction and energy
     - 🤝 **Agreeableness**: Work well with others
     - 😟 **Neuroticism**: Experience of negative emotions
4. **Submit** to see your personality prediction and detailed results

## Understanding the Big Five Traits

The application uses the **Big Five personality model** (OCEAN):

| Trait | Description |
|-------|-------------|
| **Openness** | Openness to new ideas, creativity, and curiosity |
| **Conscientiousness** | Organization, discipline, and reliability |
| **Extraversion** | Social, energetic, and outgoing nature |
| **Agreeableness** | Compassion, cooperation, and empathy |
| **Neuroticism** | Emotional stability and anxiety levels |

## Project Structure

```
Predict Personality Through Resume Analysis/
├── main.py                      # Main application file
├── training_dataset.csv         # Training data for ML model
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── .gitignore                   # Git ignore rules
├── predict_env/                 # Virtual environment (ignore)
├── Test Cases/                  # Sample resume files
└── dist/                        # Compiled executable (after build)
    └── Personality Predictor.exe
```

## Dependencies

Core dependencies are listed in `requirements.txt`:
- pandas==2.3.3
- numpy==1.23.5
- scikit-learn==1.6.1
- spacy==2.3.5
- pyresparser==1.0.6
- pdfminer.six
- python-docx
- docx2txt
- nltk==3.9.2

## Building Standalone Executable

To create a standalone `.exe` file:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "Personality Predictor" main.py
```

The executable will be in the `dist/` folder.

## Known Issues

- ⚠️ **Resume Parsing**: The cryptography library's Rust binding issue prevents full resume parsing. The app gracefully handles this and still works for personality prediction.
- The application requires ~200-300 MB disk space for the standalone executable due to bundled dependencies.

## Training Data

The model is trained on `training_dataset.csv` with the following features:
- Age
- Gender
- Openness score
- Neuroticism score
- Conscientiousness score
- Agreeableness score
- Extraversion score
- Target: Personality type

## Troubleshooting

### Application won't start
- Ensure Python 3.9+ is installed
- Verify virtual environment is activated
- Check all dependencies are installed: `pip install -r requirements.txt`

### spaCy model errors
```bash
python -m spacy download en_core_web_sm
```

### Tkinter not found (Linux)
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created with ❤️ for personality analysis and machine learning enthusiasts.

---

**Have questions or feedback?** Open an issue or contact us!

# Word Sense Disambiguation System

A Streamlit-based application that uses the Lesk Algorithm to identify the correct meaning of ambiguous words in context, leveraging WordNet for semantic relations.

## Features

- **Lesk Algorithm Implementation**: Both basic and enhanced versions
- **WordNet Integration**: Uses semantic relations (hypernyms, hyponyms) for better accuracy
- **Interactive Streamlit UI**: User-friendly interface with example sentences
- **Multiple Word Senses**: Displays all possible senses with definitions and examples

## Project Structure

```
.
├── app.py              # Streamlit application
├── wsd_system.py       # Core WSD implementation
├── requirements.txt    # Python dependencies
├── setup.bat          # Windows setup script
├── run.bat            # Windows run script
└── README.md          # This file
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
```

**Linux/Mac:**
```bash
python3 -m venv venv
```

### Step 2: Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `streamlit` - Web framework for the app
- `nltk` - Natural Language Toolkit (includes WordNet)
- `numpy` - Numerical computing library

### Step 4: Run the Application

```bash
streamlit run app.py
```

The app will automatically open in your default web browser at `http://localhost:8501`

## Usage

1. **Enter a sentence** containing an ambiguous word (e.g., "I need to deposit money at the bank")
2. **Specify the target word** to disambiguate (e.g., "bank")
3. **Choose the algorithm** (Enhanced Lesk recommended)
4. **Click "Disambiguate"** to see the results

### Example Sentences

- **Bank (Financial)**: "I need to deposit money at the bank"
- **Bank (River)**: "The fisherman sat on the river bank"
- **Bass (Fish)**: "I caught a large bass in the lake"
- **Bass (Music)**: "The bass guitar played a deep note"
- **Crane (Bird)**: "A crane flew over the marsh"
- **Crane (Machine)**: "The construction crane lifted the beam"

## How It Works

### Lesk Algorithm

The Lesk algorithm works by:

1. **Extracting context words** from the input sentence (excluding stopwords and the target word)
2. **Getting all possible senses** of the target word from WordNet
3. **Comparing context words** with words in each sense's definition and examples
4. **Selecting the sense** with the highest overlap score

### Enhanced Lesk Algorithm

The enhanced version additionally considers:

- **Hypernyms**: More general terms (e.g., "financial institution" for "bank")
- **Hyponyms**: More specific terms (e.g., "savings bank" for "bank")
- **Weighted scoring**: Direct definition words have higher weight than related terms

## Technical Details

### WordNet Integration

The system uses NLTK's WordNet, which provides:
- Synsets (sets of synonyms representing concepts)
- Definitions and examples for each sense
- Semantic relations (hypernyms, hyponyms, meronyms, etc.)
- Part-of-speech tagging

### Algorithm Complexity

- **Time Complexity**: O(n × m) where n is the number of senses and m is the average number of words per sense
- **Space Complexity**: O(n × m) for storing sense information

## Troubleshooting

### NLTK Data Download Issues

If you encounter errors about missing NLTK data, the application will automatically download:
- `punkt` (tokenizer)
- `wordnet` (semantic database)
- `stopwords` (common words to ignore)

If automatic download fails, manually download:
```python
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')
```

### Port Already in Use

If port 8501 is already in use, Streamlit will automatically use the next available port. Check the terminal output for the actual URL.

## Future Enhancements

- Statistical co-occurrence methods
- Machine learning-based approaches
- Support for multiple languages
- Batch processing of multiple sentences
- Performance metrics and evaluation

## License

This project is open source and available for educational purposes.

## Author

Word Sense Disambiguation System - Academic Project




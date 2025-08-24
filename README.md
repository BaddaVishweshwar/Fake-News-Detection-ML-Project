# Fake News Detector

A machine learning-based application that can detect whether a news article is real or fake using Natural Language Processing (NLP) techniques and Logistic Regression.

## Project Overview

This project implements a fake news detection system using the following components:
- Text preprocessing and cleaning
- TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
- Logistic Regression classifier
- Streamlit web interface for easy interaction

## Dataset

The project uses two datasets:
- `Fake.csv`: Contains fake news articles
- `True.csv`: Contains real news articles

Each dataset includes the following columns:
- title
- text
- subject
- date

## Project Structure

```
Fake News Detector/
├── Fake_News_Detection.ipynb    # Main notebook with model development
├── app.py                       # Streamlit web application
├── vectorizer.jb               # Saved TF-IDF vectorizer
├── lr_model.jb                # Saved Logistic Regression model
├── Fake.csv                    # Fake news dataset
├── True.csv                    # Real news dataset
└── README.md                   # Project documentation
```

## Requirements

- Python 3.x
- Required packages:
  - pandas
  - scikit-learn==1.7.1
  - streamlit
  - joblib
  - numpy

## Setup and Installation

1. Clone the repository or download the project files

2. Install the required packages:
```bash
pip install pandas scikit-learn==1.7.1 streamlit joblib numpy
```

3. Make sure all the dataset files (`Fake.csv` and `True.csv`) are in the project directory

## Usage

1. First, run the Jupyter notebook to train the model:
```bash
jupyter notebook Fake_News_Detection.ipynb
```
- Execute all cells to train the model and save the vectorizer and model files

2. Run the Streamlit application:
```bash
streamlit run app.py
```
- The application will start and open in your default web browser
- Enter the news article text in the provided text area
- Click "Check News" to get the prediction

## Model Details

- **Text Preprocessing**: Removes special characters, URLs, numbers, and converts text to lowercase
- **Feature Extraction**: Uses TF-IDF vectorization
- **Model**: Logistic Regression classifier
- **Performance Metrics**: The model achieves good accuracy in distinguishing between real and fake news

## Web Interface

The Streamlit interface provides:
- A clean, user-friendly design
- Text input area for news articles
- Clear indication of prediction results (Real/Fake)
- Visual feedback with color-coded results

## Limitations

- The model is trained on a specific dataset and may not generalize to all types of news articles
- The model primarily relies on text content and doesn't consider external factors
- Performance may vary based on the length and complexity of the input text

## Future Improvements

Potential enhancements for the project:
- Implement additional ML models for comparison
- Add support for URL inputs to analyze news articles directly from websites
- Include confidence scores in the predictions
- Add more features like source credibility analysis
- Expand the training dataset for better coverage

## License

This project is available for educational and research purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
# Fake-News-Detection-ML-Project

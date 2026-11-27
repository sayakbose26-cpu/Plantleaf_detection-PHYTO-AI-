# 🌿 Phyto AI – Plant Leaf Disease Detection

An AI-powered plant leaf disease detection system that uses Deep Learning and Computer Vision to identify plant diseases from leaf images and provide relevant disease information and AI-generated PDF reports.

## 🚀 Project Overview

Phyto AI is a team-based major project designed to help identify plant leaf diseases using an image classification model.

The system uses a trained Deep Learning model to classify plant leaf images into **106 different classes** and provides relevant disease information through database integration. It also uses Google's Gemini API to generate AI-powered PDF reports.

## ✨ Key Features

- 🌱 Plant leaf disease detection using Deep Learning.
- 🧠 Image classification across 106 classes.
- 📸 Image preprocessing and prediction.
- 🗄️ MySQL database integration for storing and retrieving disease information.
- 🤖 Gemini API integration for AI-generated reports.
- 📄 PDF report generation.
- 🌍 Designed to support accessible plant disease information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| TensorFlow | Deep Learning framework |
| Keras | Model development |
| MobileNetV2 | Image classification architecture |
| NumPy | Numerical operations |
| Pandas | Data processing |
| MySQL | Database management |
| Gemini API | AI-powered report generation |

## 🧠 Machine Learning Model

- Architecture: MobileNetV2
- Framework: TensorFlow / Keras
- Input Image Size: 160 × 160
- Number of Classes: 106
- Task: Multi-class plant leaf disease classification
- Dataset: PlantVillage

## ⚙️ How It Works

1. User uploads a plant leaf image.
2. The image is preprocessed and passed to the trained Deep Learning model.
3. The model predicts the corresponding plant/disease class.
4. MySQL retrieves relevant disease information.
5. Gemini API helps generate an AI-powered report.
6. A PDF report is generated with the available results and information.

## 🔑 API Configuration

This project uses the Google Gemini API.

Configure your Gemini API key securely:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key, database passwords, or other credentials to GitHub.

## 💻 Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd Phyto-AI
```

Configure your MySQL database and Gemini API key before running the application.

Run the application using your project's entry-point script.

## 👨‍💻 My Contribution

**Machine Learning Developer**

As part of the development team, my primary contribution was the Machine Learning component.

- Developed and trained the plant leaf disease classification model.
- Implemented MobileNetV2 using TensorFlow and Keras.
- Worked on image preprocessing and model prediction.
- Integrated the ML workflow with MySQL for disease information retrieval.
- Integrated Gemini API for AI-powered PDF report generation.

## 👥 Project Type

Major Academic Team Project

## 🎯 Future Improvements

- Improve model accuracy and generalization.
- Expand plant disease datasets.
- Enhance AI-generated disease reports.
- Improve model deployment and scalability.

## 📌 Disclaimer

Phyto AI is an academic project intended for educational and informational purposes. Its predictions should not replace professional agricultural diagnosis.

---

**Developed as a team project with a focus on Machine Learning, Deep Learning, and AI integration.** 🌿

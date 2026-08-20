# 📊 Product Review Analyzer

A **transparent, rule-based sentiment analysis tool** that classifies product reviews as Positive, Negative, or Neutral, while explaining exactly WHY each review got its classification. No black-box AI - just clear, understandable rules!

---

## 📋 **Table of Contents**
- [Problem Statement](#problem-statement)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [How It Works](#how-it-works)
- [Sample Output](#sample-output)
- [Screenshots](#screenshots)
- [Testing](#testing)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 **Problem Statement**

Businesses receive thousands of product reviews daily but struggle to:
- **Quickly classify** reviews as positive, negative, or neutral
- **Understand WHY** a review is classified a certain way
- **Identify common themes** and frequent terms in reviews
- **Generate actionable insights** from large volumes of review data
- **Visualize** sentiment trends and patterns

**Our Solution:** A transparent, rule-based analyzer that explains every decision and provides comprehensive reports with beautiful visualizations.

---

## ✨ **Features**

### **Core Features**
| Feature | Description |
|---------|-------------|
| 🔍 **Sentiment Analysis** | Classifies reviews as Positive, Negative, or Neutral |
| 📊 **Transparent Rules** | Shows exactly which words influenced the score |
| 📝 **Frequent Terms** | Identifies most common words and themes |
| 📄 **Multiple Reports** | Console, JSON, and Text formats |
| 📈 **Visualizations** | Pie charts, bar charts, histograms, and word clouds |
| 💬 **Single Review Mode** | Analyze individual reviews instantly |
| 🎨 **Interactive Menu** | User-friendly interface |

### **Sentiment Rules**
- ✅ **Positive Words**: +1 point (good, great, amazing, excellent)
- ❌ **Negative Words**: -1 point (bad, terrible, awful, worst)
- 📈 **Intensifiers**: Multiply by 1.5-2x (very, extremely, absolutely)
- 🔄 **Negations**: Reverse sentiment (not, never, no)
- ⚖️ **Classification**: Score > 0.5 = Positive, < -0.5 = Negative, else Neutral

---

## 🛠️ **Technologies Used**

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core programming language |
| **Pandas** | CSV file processing |
| **PrettyTable** | Formatted console output |
| **Matplotlib** | Data visualization (charts) |
| **WordCloud** | Word cloud generation |
| **Numpy** | Numerical operations |

---

## 📁 **Project Structure**


---

## 💻 **Installation**

### **Prerequisites**
- Python 3.8 or higher installed
- Git (optional)

### **Step 1: Clone or Download**
```bash
# Clone the repository
git clone https://github.com/yourusername/product-review-analyzer.git

cd product-review-analyzer


# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate



pip install -r requirements.txt


Review: "This product is absolutely amazing!"
         ↓
    Clean Text
         ↓
    Tokenize Words
         ↓
    Check for Rules
         ↓
    Calculate Score
         ↓
    Classify Sentiment


cd product-review-analyzer


Step 3: Create Virtual Environment (Recommended)
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

Step 4: Install Dependencies
pip install -r requirements.txt

Step 5: Install Additional Packages
# For visualizations
pip install matplotlib wordcloud


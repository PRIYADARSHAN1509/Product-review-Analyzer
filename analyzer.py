"""
Main analyzer class that orchestrates sentiment analysis and reporting.
"""
import pandas as pd
from typing import Dict, List, Tuple
from sentiment import SentimentAnalyzer
from frequency_analyzer import FrequencyAnalyzer

class ReviewAnalyzer:
    """
    Main orchestrator for review analysis.
    """
    
    def __init__(self):
        self.sentiment_analyzer = SentimentAnalyzer()
        self.frequency_analyzer = FrequencyAnalyzer()
        self.results = []
    
    def load_reviews(self, csv_path: str) -> List[str]:
        """
        Load reviews from CSV file.
        """
        try:
            df = pd.read_csv(csv_path)
            # Look for review text column (try common names)
            review_columns = ['review', 'review_text', 'text', 'comment', 'Review', 'Review_Text']
            
            review_col = None
            for col in review_columns:
                if col in df.columns:
                    review_col = col
                    break
            
            if review_col is None:
                # Use first column
                review_col = df.columns[0]
                print(f"Using '{review_col}' as review column")
            
            # Convert to list and handle NaN
            reviews = df[review_col].fillna('').astype(str).tolist()
            # Remove empty reviews
            reviews = [r for r in reviews if r.strip()]
            
            print(f"✅ Loaded {len(reviews)} reviews from {csv_path}")
            return reviews
            
        except FileNotFoundError:
            print(f"❌ Error: File '{csv_path}' not found.")
            return []
        except Exception as e:
            print(f"❌ Error loading file: {e}")
            return []
    
    def analyze_reviews(self, reviews: List[str]) -> List[Dict]:
        """
        Analyze all reviews and return results.
        """
        results = []
        
        print(f"\n📊 Analyzing {len(reviews)} reviews...")
        print("-" * 50)
        
        for i, review in enumerate(reviews, 1):
            sentiment_result = self.sentiment_analyzer.analyze_sentiment(review)
            
            result = {
                'review_id': i,
                'review_text': review,
                'sentiment_score': sentiment_result['score'],
                'sentiment': sentiment_result['sentiment'],
                'positive_words': sentiment_result['positive_words'],
                'negative_words': sentiment_result['negative_words'],
                'explanation': sentiment_result['explanation']
            }
            results.append(result)
            
            # Print progress
            sentiment_emoji = '😊' if sentiment_result['sentiment'] == 'Positive' else '😞' if sentiment_result['sentiment'] == 'Negative' else '😐'
            print(f"{i}. {sentiment_emoji} {sentiment_result['sentiment']} (Score: {sentiment_result['score']:.2f})")
        
        self.results = results
        return results
    
    def get_summary(self, results: List[Dict]) -> Dict:
        """
        Generate summary statistics from analysis results.
        """
        total = len(results)
        if total == 0:
            return {'total': 0, 'positive': 0, 'negative': 0, 'neutral': 0}
        
        sentiment_counts = {'Positive': 0, 'Negative': 0, 'Neutral': 0}
        for result in results:
            sentiment_counts[result['sentiment']] += 1
        
        return {
            'total': total,
            'positive': sentiment_counts['Positive'],
            'negative': sentiment_counts['Negative'],
            'neutral': sentiment_counts['Neutral'],
            'positive_percentage': (sentiment_counts['Positive'] / total) * 100,
            'negative_percentage': (sentiment_counts['Negative'] / total) * 100,
            'neutral_percentage': (sentiment_counts['Neutral'] / total) * 100
        }
    
    def get_frequent_terms(self, reviews: List[str]) -> Dict:
        """
        Get frequent terms from all reviews.
        """
        return self.frequency_analyzer.get_frequent_words(reviews)
    
    def get_sentiment_terms(self, reviews: List[str], sentiments: List[str]) -> Dict:
        """
        Get frequent terms grouped by sentiment.
        """
        return self.frequency_analyzer.get_word_frequency_by_sentiment(reviews, sentiments)

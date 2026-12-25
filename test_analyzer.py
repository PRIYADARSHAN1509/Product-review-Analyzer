"""
Test cases for Product Review Analyzer.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import unittest
from sentiment import SentimentAnalyzer
from frequency_analyzer import FrequencyAnalyzer
from analyzer import ReviewAnalyzer

class TestSentimentAnalyzer(unittest.TestCase):
    """Test cases for SentimentAnalyzer class."""
    
    def setUp(self):
        self.analyzer = SentimentAnalyzer()
    
    def test_positive_sentiment(self):
        """Test 1: Review with clear positive sentiment."""
        review = "This product is excellent and amazing!"
        result = self.analyzer.analyze_sentiment(review)
        self.assertEqual(result['sentiment'], 'Positive')
        self.assertGreater(result['score'], 0.5)
    
    def test_negative_sentiment(self):
        """Test 2: Review with clear negative sentiment."""
        review = "Terrible quality, very disappointing."
        result = self.analyzer.analyze_sentiment(review)
        self.assertEqual(result['sentiment'], 'Negative')
        self.assertLess(result['score'], -0.5)
    
    def test_neutral_sentiment(self):
        """Test 3: Review with neutral sentiment."""
        review = "The product is okay, nothing special."
        result = self.analyzer.analyze_sentiment(review)
        self.assertEqual(result['sentiment'], 'Neutral')
        self.assertTrue(-0.5 <= result['score'] <= 0.5)
    
    def test_negation_handling(self):
        """Test 4: Review with negation that should reverse sentiment."""
        review = "Not good at all, very bad experience."
        result = self.analyzer.analyze_sentiment(review)
        # Should detect negation
        self.assertIn('not', review.lower())
        self.assertEqual(result['sentiment'], 'Negative')
    
    def test_empty_review(self):
        """Test 5: Empty or invalid review."""
        review = ""
        result = self.analyzer.analyze_sentiment(review)
        self.assertEqual(result['sentiment'], 'Neutral')
        self.assertEqual(result['score'], 0.0)
    
    def test_mixed_sentiment(self):
        """Test 6: Review with mixed positive and negative."""
        review = "Good product but expensive."
        result = self.analyzer.analyze_sentiment(review)
        self.assertIn('good', ' '.join(result['positive_words']))
        self.assertIn('expensive', ' '.join(result['negative_words']))

class TestFrequencyAnalyzer(unittest.TestCase):
    """Test cases for FrequencyAnalyzer class."""
    
    def setUp(self):
        self.analyzer = FrequencyAnalyzer()
    
    def test_frequent_words(self):
        """Test 7: Word frequency analysis."""
        reviews = [
            "Great product great quality",
            "Good quality product",
            "Product works great"
        ]
        result = self.analyzer.get_frequent_words(reviews, n=3)
        top_words = [word for word, _ in result['top_words']]
        self.assertIn('great', top_words)
        self.assertIn('product', top_words)
        self.assertIn('quality', top_words)

class TestReviewAnalyzer(unittest.TestCase):
    """Test cases for ReviewAnalyzer class."""
    
    def test_summary_generation(self):
        """Test 8: Summary statistics generation."""
        analyzer = ReviewAnalyzer()
        test_results = [
            {'sentiment': 'Positive', 'score': 1.5},
            {'sentiment': 'Negative', 'score': -1.0},
            {'sentiment': 'Neutral', 'score': 0.0},
            {'sentiment': 'Positive', 'score': 0.8}
        ]
        summary = analyzer.get_summary(test_results)
        self.assertEqual(summary['total'], 4)
        self.assertEqual(summary['positive'], 2)
        self.assertEqual(summary['negative'], 1)
        self.assertEqual(summary['neutral'], 1)

class TestRegressions(unittest.TestCase):
    """Cases that the original code got wrong."""
    
    def setUp(self):
        self.analyzer = SentimentAnalyzer()
    
    def check(self, review, sentiment, score):
        result = self.analyzer.analyze_sentiment(review)
        self.assertEqual((result['sentiment'], result['score']),
                         (sentiment, score), review)
    
    def test_negated_positive(self):
        self.check("not good", "Negative", -1.0)
        self.check("I do not recommend this", "Negative", -1.0)
    
    def test_negated_negative(self):
        self.check("not bad", "Positive", 1.0)
    
    def test_contractions(self):
        self.check("It isn't good", "Negative", -1.0)
        self.check("It isn\u2019t good", "Negative", -1.0)
    
    def test_intensifier_counted_once(self):
        self.check("very good", "Positive", 2.25)
        self.check("not very good", "Negative", -1.0)
    
    def test_visualizer_method_used_by_main_exists(self):
        import main
        if main.HAS_VISUALIZER:
            self.assertTrue(hasattr(main.Visualizer, 'generate_all'))
    
    def test_default_csv_exists(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, 'main.py'), encoding='utf-8') as f:
            source = f.read()
        self.assertIn('"review.csv"', source)
        self.assertTrue(os.path.exists(os.path.join(here, 'review.csv')))

if __name__ == '__main__':
    unittest.main(verbosity=2)

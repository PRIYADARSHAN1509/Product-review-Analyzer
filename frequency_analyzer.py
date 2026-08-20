"""
Module for analyzing word frequencies in reviews.
"""
from collections import Counter
from typing import List, Dict, Tuple
import re

class FrequencyAnalyzer:
    """
    Analyzes frequent words and terms in reviews.
    """
    
    def __init__(self):
        # Common words to ignore (stop words)
        self.stop_words = {
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves',
            'you', 'your', 'yours', 'he', 'him', 'his', 'she', 'her',
            'it', 'its', 'they', 'them', 'their', 'am', 'is', 'are',
            'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had',
            'do', 'does', 'did', 'will', 'would', 'could', 'should',
            'may', 'might', 'must', 'shall', 'can', 'the', 'a', 'an',
            'this', 'that', 'these', 'those', 'some', 'any', 'no',
            'every', 'each', 'either', 'neither', 'so', 'very', 'too',
            'really', 'quite', 'pretty', 'actually', 'just', 'even'
        }
    
    def clean_word(self, word: str) -> str:
        """
        Clean a word for frequency analysis.
        """
        word = word.lower().strip()
        # Remove punctuation
        word = re.sub(r'[^a-zA-Z]', '', word)
        return word
    
    def get_frequent_words(self, reviews: List[str], n: int = 20) -> Dict:
        """
        Get the n most frequent words from reviews.
        """
        word_counter = Counter()
        
        for review in reviews:
            # Split into words
            words = review.lower().split()
            for word in words:
                cleaned = self.clean_word(word)
                # Skip short words and stop words
                if len(cleaned) > 2 and cleaned not in self.stop_words:
                    word_counter[cleaned] += 1
        
        # Get top n words
        top_words = word_counter.most_common(n)
        
        return {
            'top_words': top_words,
            'total_unique_words': len(word_counter),
            'total_words': sum(word_counter.values())
        }
    
    def get_word_frequency_by_sentiment(self, reviews: List[str], 
                                       sentiments: List[str]) -> Dict:
        """
        Get frequent words grouped by sentiment category.
        """
        # Group reviews by sentiment
        grouped = {'Positive': [], 'Negative': [], 'Neutral': []}
        
        for review, sentiment in zip(reviews, sentiments):
            if sentiment in grouped:
                grouped[sentiment].append(review)
        
        result = {}
        for sentiment, review_list in grouped.items():
            if review_list:
                freq_data = self.get_frequent_words(review_list, n=10)
                result[sentiment] = freq_data['top_words']
        
        return result

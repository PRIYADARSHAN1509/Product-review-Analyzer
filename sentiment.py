"""
Sentiment analysis module with transparent rule-based system.
"""
import re
from typing import Dict, List, Tuple

class SentimentAnalyzer:
    """
    Transparent rule-based sentiment analyzer.
    Every rule is clearly defined and explainable.
    """
    
    def __init__(self):
        # Positive sentiment words (EXPANDED - REMOVED 'made')
        self.positive_words = {
            'excellent', 'amazing', 'great', 'good', 'fantastic', 'wonderful',
            'perfect', 'love', 'awesome', 'best', 'impressive', 'outstanding',
            'superb', 'brilliant', 'exceptional', 'fabulous', 'terrific',
            'satisfied', 'happy', 'pleased', 'delightful', 'recommend',
            'worth', 'value', 'reliable', 'durable', 'easy', 'simple',
            'fast', 'quick', 'efficient', 'helpful', 'useful', 'beautiful',
            'comfortable', 'high', 'quality', 'well', 'sturdy',  # ← REMOVED 'made'
            'versatile', 'marvelous', 'incredible', 'unbelievable', 'spectacular',
            'suggest', 'endorse', 'approve', 'dependable', 'trustworthy',
            'consistent', 'long-lasting', 'robust', 'effective', 'productive',
            'streamlined', 'genius', 'innovative', 'revolutionary', 'game-changing'
        }
        
        # Negative sentiment words (EXPANDED)
        self.negative_words = {
            'poor', 'bad', 'terrible', 'awful', 'horrible', 'disappointing',
            'disappointed', 'waste', 'useless', 'worst', 'defective',
            'broken', 'cheap', 'flimsy', 'frustrating', 'annoying',
            'difficult', 'hard', 'slow', 'expensive', 'overpriced',
            'unreliable', 'disgusting', 'uncomfortable', 'ugly',
            'inferior', 'damaged', 'faulty', 'garbage', 'hate',
            'wasted', 'wasting', 'worthless', 'pathetic', 'dreadful',
            'lousy', 'crummy', 'mediocre', 'substandard', 'unsatisfactory',
            'inadequate', 'flawed', 'imperfect', 'irritating', 'infuriating',
            'costly', 'pricey', 'repulsive', 'revolting', 'unpleasant',
            'unsuitable', 'cracked', 'shattered', 'scam', 'fraud',
            'fake', 'counterfeit', 'regret', 'disaster', 'nightmare'
        }
        
        # Intensifiers (boost the sentiment)
        self.intensifiers = {
            'very': 1.5, 'extremely': 2.0, 'absolutely': 2.0,
            'really': 1.5, 'incredibly': 1.8, 'completely': 1.5,
            'highly': 1.5, 'totally': 1.5, 'perfectly': 1.5,
            'quite': 1.3, 'pretty': 1.3, 'so': 1.4, 'too': 1.3,
            'utterly': 2.0, 'thoroughly': 1.6, 'exceptionally': 1.8,
            'genuinely': 1.4, 'definitely': 1.4, 'certainly': 1.4
        }
        
        # Negation words (reverse sentiment)
        self.negations = {
            'not', 'no', 'never', 'neither', 'nor', 'nothing',
            'none', 'cannot', 'cant', 'isnt', 'arent', 'wasnt',
            'werent', 'dont', 'doesnt', 'didnt', 'wont', 'wouldnt',
            'couldnt', 'shouldnt', 'hasnt', 'havent', 'hadnt',
            'nobody', 'nowhere', 'noone', 'without'
        }
    
    def clean_text(self, text: str) -> str:
        """Clean text by removing special characters and extra spaces."""
        text = text.lower()
        # Drop apostrophes first so "isn't" stays one word ("isnt")
        text = re.sub(r"['’]", '', text)
        text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
        text = ' '.join(text.split())
        return text
    
    def get_words(self, text: str) -> List[str]:
        """Split text into words and clean."""
        cleaned = self.clean_text(text)
        return cleaned.split()
    
    def analyze_sentiment(self, review_text: str) -> Dict:
        """Analyze sentiment of a review using transparent rules."""
        words = self.get_words(review_text)
        
        score = 0.0
        positive_found = []
        negative_found = []
        modifiers = []
        
        # Each sentiment word is scored exactly once, using the words before it
        for i, word in enumerate(words):
            if word in self.positive_words:
                polarity = 1
            elif word in self.negative_words:
                polarity = -1
            else:
                continue
            
            previous = words[i - 1] if i > 0 else None
            intensifier = previous if previous in self.intensifiers else None
            # A negation affects the next 3 words
            negation = next((w for w in reversed(words[max(0, i - 3):i])
                             if w in self.negations), None)
            
            phrase = f"{intensifier} {word}" if intensifier else word
            
            if negation:
                score -= polarity * 1.0
                polarity = -polarity
                phrase = f"{negation} {phrase}"
                modifiers.append(f"negation: {negation} + {word}")
            elif intensifier:
                score += polarity * 1.5 * self.intensifiers[intensifier]
                modifiers.append(f"intensified: {intensifier} + {word}")
            else:
                score += polarity * 1.0
            
            (positive_found if polarity > 0 else negative_found).append(phrase)
        
        # Determine sentiment category
        if score > 0.5:
            sentiment = "Positive"
        elif score < -0.5:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        # Build explanation
        explanation = self.build_explanation(
            score, sentiment, positive_found, negative_found, modifiers
        )
        
        return {
            'score': round(score, 2),
            'sentiment': sentiment,
            'positive_words': list(set(positive_found)),
            'negative_words': list(set(negative_found)),
            'modifiers': modifiers,
            'explanation': explanation
        }
    
    def build_explanation(self, score: float, sentiment: str, 
                         pos_words: List, neg_words: List, 
                         modifiers: List) -> str:
        """Create human-readable explanation of sentiment analysis."""
        parts = []
        
        parts.append(f"Sentiment Score: {score:.2f}")
        parts.append(f"Classification: {sentiment}")
        
        if pos_words:
            parts.append(f"Positive words found: {', '.join(pos_words)}")
        if neg_words:
            parts.append(f"Negative words found: {', '.join(neg_words)}")
        if modifiers:
            parts.append(f"Modifiers applied: {', '.join(set(modifiers))}")
        
        # Scoring explanation
        if score > 0.5:
            parts.append("📈 Score > 0.5 → Positive review")
        elif score < -0.5:
            parts.append("📉 Score < -0.5 → Negative review")
        else:
            parts.append("⚖️ Score between -0.5 and 0.5 → Neutral review")
        
        return " | ".join(parts)

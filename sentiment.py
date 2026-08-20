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
        negated_words = []
        
        # Track negation context
        i = 0
        while i < len(words):
            word = words[i]
            
            # Check for negation
            if word in self.negations:
                # Look at next 3 words for affected terms
                for j in range(1, min(4, len(words) - i)):
                    next_word = words[i + j]
                    if next_word in self.positive_words:
                        score -= 1.0
                        negated_words.append(f"NOT({next_word})")
                        modifiers.append(f"negation: {word} + {next_word}")
                    elif next_word in self.negative_words:
                        score += 1.0
                        negated_words.append(f"NOT({next_word})")
                        modifiers.append(f"negation: {word} + {next_word}")
                i += 1
                continue
            
            # Check for intensifier
            intensity = 1.0
            if word in self.intensifiers:
                intensity = self.intensifiers[word]
                if i + 1 < len(words):
                    next_word = words[i + 1]
                    if next_word in self.positive_words:
                        score += 1.5 * intensity
                        positive_found.append(f"{word} {next_word}")
                        modifiers.append(f"intensified: {word} + {next_word}")
                    elif next_word in self.negative_words:
                        score -= 1.5 * intensity
                        negative_found.append(f"{word} {next_word}")
                        modifiers.append(f"intensified: {word} + {next_word}")
                i += 1
                continue
            
            # Check for positive word
            if word in self.positive_words and word not in negated_words:
                score += 1.0
                positive_found.append(word)
            # Check for negative word
            elif word in self.negative_words and word not in negated_words:
                score -= 1.0
                negative_found.append(word)
            
            i += 1
        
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

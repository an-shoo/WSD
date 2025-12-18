"""
Word Sense Disambiguation System
Implements Lesk algorithm for WSD using WordNet
"""

import nltk
from nltk.corpus import wordnet as wn
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from collections import Counter
import re

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)


class WordSenseDisambiguator:
    """Word Sense Disambiguation using Lesk Algorithm"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def get_word_senses(self, word):
        """Get all possible senses (synsets) for a word"""
        return wn.synsets(word)
    
    def get_gloss_words(self, synset):
        """Extract words from synset definition and examples"""
        gloss = synset.definition()
        examples = ' '.join(synset.examples())
        all_text = gloss + ' ' + examples
        
        # Tokenize and clean
        words = word_tokenize(all_text.lower())
        words = [w for w in words if w.isalnum() and w not in self.stop_words]
        return set(words)
    
    def get_context_words(self, sentence, target_word):
        """Extract context words from sentence (excluding target word)"""
        # Tokenize sentence
        words = word_tokenize(sentence.lower())
        # Remove punctuation and stopwords, exclude target word
        context = [w for w in words 
                  if w.isalnum() 
                  and w not in self.stop_words 
                  and w != target_word.lower()]
        return set(context)
    
    def lesk_algorithm(self, sentence, target_word):
        """
        Simplified Lesk Algorithm:
        1. Get all senses of the target word
        2. For each sense, get words from its definition and examples
        3. Compare with context words from the sentence
        4. Return the sense with maximum overlap
        """
        # Get all senses for the target word
        senses = self.get_word_senses(target_word)
        
        if not senses:
            return None, "No senses found for this word"
        
        # Get context words from sentence
        context_words = self.get_context_words(sentence, target_word)
        
        if not context_words:
            # If no context, return the most common sense
            return senses[0], "No context available, returning most common sense"
        
        # Calculate overlap for each sense
        best_sense = None
        max_overlap = -1
        
        for sense in senses:
            gloss_words = self.get_gloss_words(sense)
            # Calculate overlap
            overlap = len(context_words.intersection(gloss_words))
            
            if overlap > max_overlap:
                max_overlap = overlap
                best_sense = sense
        
        # If no overlap found, return most common sense
        if max_overlap == 0:
            return senses[0], "No overlap found, returning most common sense"
        
        return best_sense, f"Overlap score: {max_overlap}"
    
    def enhanced_lesk(self, sentence, target_word):
        """
        Enhanced Lesk Algorithm with:
        - Hypernyms and hyponyms
        - Related synsets
        """
        senses = self.get_word_senses(target_word)
        
        if not senses:
            return None, "No senses found for this word"
        
        context_words = self.get_context_words(sentence, target_word)
        
        if not context_words:
            return senses[0], "No context available, returning most common sense"
        
        best_sense = None
        max_score = -1
        
        for sense in senses:
            # Get words from definition
            gloss_words = self.get_gloss_words(sense)
            
            # Get words from hypernyms
            hypernym_words = set()
            for hypernym in sense.hypernyms():
                hypernym_words.update(self.get_gloss_words(hypernym))
            
            # Get words from hyponyms (limited to avoid too many)
            hyponym_words = set()
            for hyponym in sense.hyponyms()[:5]:  # Limit to 5
                hyponym_words.update(self.get_gloss_words(hyponym))
            
            # Combine all related words
            all_related_words = gloss_words.union(hypernym_words).union(hyponym_words)
            
            # Calculate overlap (weighted: direct gloss > hypernyms > hyponyms)
            direct_overlap = len(context_words.intersection(gloss_words)) * 2
            hypernym_overlap = len(context_words.intersection(hypernym_words))
            hyponym_overlap = len(context_words.intersection(hyponym_words))
            
            total_score = direct_overlap + hypernym_overlap + hyponym_overlap
            
            if total_score > max_score:
                max_score = total_score
                best_sense = sense
        
        if max_score == 0:
            return senses[0], "No overlap found, returning most common sense"
        
        return best_sense, f"Enhanced score: {max_score}"
    
    def get_sense_info(self, synset):
        """Get detailed information about a synset"""
        if synset is None:
            return {}
        
        info = {
            'name': synset.name(),
            'definition': synset.definition(),
            'examples': synset.examples(),
            'pos': synset.pos(),
            'lemmas': [lemma.name() for lemma in synset.lemmas()],
            'hypernyms': [h.name() for h in synset.hypernyms()[:3]],
            'hyponyms': [h.name() for h in synset.hyponyms()[:3]],
        }
        return info
    
    def disambiguate(self, sentence, target_word, use_enhanced=True):
        """
        Main disambiguation method
        Returns the best sense and all possible senses
        """
        if use_enhanced:
            best_sense, score_info = self.enhanced_lesk(sentence, target_word)
        else:
            best_sense, score_info = self.lesk_algorithm(sentence, target_word)
        
        all_senses = self.get_word_senses(target_word)
        all_senses_info = [self.get_sense_info(sense) for sense in all_senses]
        
        return {
            'best_sense': self.get_sense_info(best_sense),
            'all_senses': all_senses_info,
            'score_info': score_info,
            'target_word': target_word,
            'sentence': sentence
        }


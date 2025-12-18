"""
Streamlit App for Word Sense Disambiguation
"""

import streamlit as st
from wsd_system import WordSenseDisambiguator

# Page configuration
st.set_page_config(
    page_title="Word Sense Disambiguation System",
    page_icon="🔍",
    layout="wide"
)

# Initialize the WSD system
@st.cache_resource
def load_wsd_system():
    return WordSenseDisambiguator()

wsd = load_wsd_system()

# Title and description
st.title("🔍 Word Sense Disambiguation System")
st.markdown("""
This application uses the **Lesk Algorithm** to identify the correct meaning of ambiguous words in context.
It leverages **WordNet** for semantic relations to disambiguate word senses.

### How it works:
1. Enter a sentence containing an ambiguous word
2. Specify the target word to disambiguate
3. The system will analyze the context and identify the most appropriate sense
""")

# Sidebar for settings
st.sidebar.header("⚙️ Settings")
algorithm_type = st.sidebar.radio(
    "Algorithm Type",
    ["Enhanced Lesk (Recommended)", "Basic Lesk"],
    help="Enhanced Lesk uses hypernyms and hyponyms for better accuracy"
)

use_enhanced = algorithm_type == "Enhanced Lesk (Recommended)"

# Example sentences
st.sidebar.header("📝 Example Sentences")
examples = {
    "Bank (Financial)": ("I need to deposit money at the bank", "bank"),
    "Bank (River)": ("The fisherman sat on the river bank", "bank"),
    "Bass (Fish)": ("I caught a large bass in the lake", "bass"),
    "Bass (Music)": ("The bass guitar played a deep note", "bass"),
}

for label, (sentence, word) in examples.items():
    if st.sidebar.button(f"📌 {label}", key=f"ex_{label}"):
        st.session_state.example_sentence = sentence
        st.session_state.example_word = word

# Main input area
st.header("Input")

col1, col2 = st.columns([2, 1])

with col1:
    sentence = st.text_area(
        "Enter a sentence:",
        value=st.session_state.get('example_sentence', ''),
        height=100,
        placeholder="Example: I need to deposit money at the bank"
    )

with col2:
    target_word = st.text_input(
        "Target word to disambiguate:",
        value=st.session_state.get('example_word', ''),
        placeholder="Example: bank"
    )

# Process button
if st.button("🔍 Disambiguate", type="primary"):
    if not sentence or not target_word:
        st.error("Please enter both a sentence and a target word.")
    elif target_word.lower() not in sentence.lower():
        st.warning(f"⚠️ The word '{target_word}' was not found in the sentence. Please check your input.")
    else:
        with st.spinner("Analyzing word senses..."):
            result = wsd.disambiguate(sentence, target_word, use_enhanced=use_enhanced)
        
        # Display results
        st.header("Results")
        
        # Best sense
        st.subheader("✅ Best Sense (Selected)")
        best_sense = result['best_sense']
        
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**Sense:** `{best_sense['name']}`")
            st.markdown(f"**Part of Speech:** {best_sense['pos'].upper()}")
            st.markdown(f"**Definition:** {best_sense['definition']}")
            
            if best_sense['examples']:
                st.markdown("**Examples:**")
                for ex in best_sense['examples']:
                    st.markdown(f"- *{ex}*")
        
        with col2:
            st.info(f"**{result['score_info']}**")
        
        # Related words
        if best_sense['lemmas']:
            st.markdown(f"**Related words:** {', '.join(best_sense['lemmas'][:5])}")
        
        # Hypernyms and Hyponyms
        if best_sense['hypernyms']:
            st.markdown(f"**Hypernyms (more general):** {', '.join(best_sense['hypernyms'])}")
        
        if best_sense['hyponyms']:
            st.markdown(f"**Hyponyms (more specific):** {', '.join(best_sense['hyponyms'])}")
        
        # All senses
        st.subheader("📚 All Possible Senses")
        
        if len(result['all_senses']) > 1:
            st.markdown(f"Found **{len(result['all_senses'])}** possible senses for '{target_word}':")
            
            for idx, sense in enumerate(result['all_senses'], 1):
                with st.expander(f"Sense {idx}: {sense['name']} ({sense['pos'].upper()})"):
                    st.markdown(f"**Definition:** {sense['definition']}")
                    if sense['examples']:
                        st.markdown("**Examples:**")
                        for ex in sense['examples']:
                            st.markdown(f"- *{ex}*")
                    if sense['lemmas']:
                        st.markdown(f"**Related words:** {', '.join(sense['lemmas'][:5])}")
        else:
            st.info(f"Only one sense found for '{target_word}'")

# Information section
st.markdown("---")
st.header("ℹ️ About Word Sense Disambiguation")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### What is WSD?
    Word Sense Disambiguation (WSD) is the task of determining which 
    sense of a word is used in a given context. Many words have multiple 
    meanings, and WSD helps identify the correct one.
    
    ### Lesk Algorithm
    The Lesk algorithm compares the context words in a sentence with 
    the definitions and examples of each possible word sense. The sense 
    with the highest overlap is selected.
    """)

with col2:
    st.markdown("""
    ### Enhanced Features
    - **Hypernyms**: More general terms (e.g., "animal" for "dog")
    - **Hyponyms**: More specific terms (e.g., "poodle" for "dog")
    - **WordNet Integration**: Uses semantic relations from WordNet
    
    ### Use Cases
    - Natural Language Processing
    - Machine Translation
    - Information Retrieval
    - Question Answering Systems
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit, NLTK, and WordNet")


import google.generativeai as genai
from typing import List, Dict
from config import Config

class LLMInterface:
    """Interface for interacting with Language Models (Gemini)."""
    
    def __init__(self, api_key: str = None, model: str = None):
        self.api_key = api_key or Config.GEMINI_API_KEY
        self.model = model or Config.LLM_MODEL
        
        # Configure Gemini
        if not self.api_key:
            print("Warning: GEMINI_API_KEY is not set.")
        else:
            try:
                genai.configure(api_key=self.api_key)
            except Exception as e:
                print(f"Error configuring Gemini client: {e}")
    
    def construct_prompt(self, query: str, retrieved_chunks: List[Dict]) -> str:
        """Construct a prompt with retrieved context."""
        context_parts = []
        
        for i, chunk in enumerate(retrieved_chunks, 1):
            context_parts.append(
                f"Source {i} ({chunk['title']}):\n{chunk['content']}\n"
            )
        
        context = "\n".join(context_parts)
        
        prompt = f"""Context:
{context}

Question: {query}

Please answer the question using ONLY the information provided in the context above. If the context doesn't contain enough information to answer the question, please say "I don't have enough information in the provided context to answer this question."

Answer:"""
        
        return prompt
    
    def generate_response(self, prompt: str) -> str:
        """Generate response using the LLM."""
        try:
            model = genai.GenerativeModel(self.model)
            
            # Prepend system instruction as Gemini doesn't use system roles in the same way as OpenAI Chat
            full_prompt = f"You are a helpful assistant that answers questions based only on the provided context. Do not use external knowledge.\n\n{prompt}"
            
            generation_config = genai.types.GenerationConfig(
                max_output_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE
            )

            response = model.generate_content(
                full_prompt,
                generation_config=generation_config
            )
            
            return response.text.strip()
        
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def generate_grounded_response(self, query: str, retrieved_chunks: List[Dict]) -> Dict:
        """Generate a grounded response with sources."""
        prompt = self.construct_prompt(query, retrieved_chunks)
        response = self.generate_response(prompt)
        
        return {
            'query': query,
            'response': response,
            'sources': retrieved_chunks,
            'prompt_used': prompt
        }
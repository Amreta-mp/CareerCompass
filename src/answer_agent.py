# src/answer_agent.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

PROMPT = """You are CareerCompass, an assistant that provides concise, practical career guidance for students.
Use the CONTEXT snippets (if any) and answer the USER query in a clear, step-by-step manner with suggestions and resources.

CONTEXT:
{context}

USER QUERY:
{question}

Answer:
"""

def answer_from_context(question, context_docs, model_name="gpt-4o-mini", temperature=0.2):
    # Combine retrieved context
    context_text = "\n\n---\n\n".join([d.page_content for d in context_docs]) if context_docs else "No context available."
    
    # Define prompt template
    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=PROMPT
    )
    
    # Initialize model
    llm = ChatOpenAI(model_name=model_name, temperature=temperature)
    
    # Create a runnable pipeline
    chain = prompt | llm | StrOutputParser()
    
    # Generate response
    resp = chain.invoke({"context": context_text, "question": question})
    return resp

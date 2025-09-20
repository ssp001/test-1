from langchain_community.tools import DuckDuckGoSearchRun 
#%%

# Allowed medical keywords
allowed_keywords = ["disease", "symptom", "medicine", "treatment", "health", "vaccine"]

def Search_tool(q: str):
    """Internet search ONLY for medicine or health-related queries"""
    if any(word.lower() in q.lower() for word in allowed_keywords):
        search = DuckDuckGoSearchRun()
        result = search.run(q)
        return result
    else:
        return "Web search skipped: only medical or health-related queries allowed."
# %%

from app.graph.graph import rag_graph


result = rag_graph.invoke(
    {
        "query": "Who won the FIFA World Cup in 1986?",
        "rewrite_count": 0,
    }
)


print("\nANSWER:")
print(result["answer"])


print("\nSOURCES:")

for source in result.get("sources", []):
    print(source)
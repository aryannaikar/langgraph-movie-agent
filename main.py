from graph import graph

user_prompt = input(
    "Movie Idea: "
)

try:
    result = graph.invoke(
        {
            "idea": user_prompt,
            "outline": "",
            "story": "",
            "characters": "",
            "review": "",
            "score": 0,
            "retry_count": 0,
            "final_story": ""
        }
    )
except Exception as e:
    print(f"\\nException occurred:\\n{e}")
    import traceback
    traceback.print_exc()
    result = {"final_story": "Execution failed"}


print(
    "\n========================"
)
print(
    "CAST"
)
print(
    "========================\n"
)
print(
    result.get("characters", "No cast found")
)

print(
    "\n========================"
)
print(
    "FINAL STORY"
)
print(
    "========================\n"
)

print(
    result.get("final_story", "")
)
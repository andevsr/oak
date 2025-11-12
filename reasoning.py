import subprocess
from memory import Memory

class Thinker:
    def __init__(self, model="llama3", memory_db="data/thoughts.db"):
        self.model = model
        self.memory = Memory(memory_db)

    def reflect(self, new_thought: str):
        """
        Retrieve related thoughts and use the local LLM to generate a reflection or insight.
        """
        related = self.memory.search_semantic(new_thought, top_k=3)
        context = "\n".join([t for _, t in related])

        prompt = f"""
        You are Oak — a personal thinking assistant that helps its user reflect wisely.
        Here are some of your past thoughts:
        {context}

        The new thought is: "{new_thought}"

        Analyze connections between the new thought and the past ones.
        Offer a short, insightful reflection (2–4 sentences).
        """

        # run Ollama locally
        process = subprocess.run(
            ["ollama", "run", self.model],
            input=prompt.encode("utf-8"),
            capture_output=True
        )

        output = process.stdout.decode("utf-8").strip()
        return output

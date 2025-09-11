class Agent:
    def __init__(self, name="Default Agent"):
        self.name = name

class Runner:
    def run(self):
        return "Runner is running..."

class OpenAIChatCompletionsModel:
    def __init__(self, model="gemini-2.0-flash"):
        self.model = model

class RunConfig:
    def __init__(self, config="default"):
        self.config = config

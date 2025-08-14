import google.generativeai as genai

genai.configure(api_key="AIzaSyBxE8tkgQSNwb5r1OOO7WA4kZVbzs5xpr0")  # Replace with your API key

# List available models
models = genai.list_models()
for model in models:
    print(model.name)

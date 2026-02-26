import urllib.request
import json
import urllib.error

def chat_with_llama():
    print("==========================================================")
    print("🤖 Welcome to the Terminal Chat with Llama 3 (via Ollama)!")
    print("==========================================================")
    print("Type 'exit' or 'quit' to end the conversation.\n")
    
    url = "http://localhost:11434/api/generate"
    model = "llama3"  # Default Ollama Llama 3 model
    
    # Check if Ollama is running
    try:
        req = urllib.request.Request("http://localhost:11434/api/tags", method="GET")
        with urllib.request.urlopen(req) as response:
            pass
    except urllib.error.URLError:
        print("❌ Error: Could not connect to local Ollama instance.")
        print("Please install Ollama from https://ollama.com/ and pull the Llama 3 model.")
        print("To download and run the model, open a terminal and run:")
        print("    ollama run llama3")
        return

    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            if not user_input.strip():
                continue
            
            data = {
                "model": model,
                "prompt": user_input,
                "stream": True
            }
            
            req = urllib.request.Request(
                url, 
                data=json.dumps(data).encode("utf-8"), 
                headers={"Content-Type": "application/json"}
            )
            
            print("Llama 3: ", end="", flush=True)
            with urllib.request.urlopen(req) as response:
                for line in response:
                    if line:
                        chunk = json.loads(line.decode("utf-8"))
                        response_text = chunk.get("response", "")
                        print(response_text, end="", flush=True)
                        if chunk.get("done"):
                            break
            print() # Print new line after response
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    chat_with_llama()

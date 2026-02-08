from .agent import agent

def main():
    print("🏯 台灣廟宇靈籤 AI (Taiwan Temple Fortune AI)")
    print("輸入 'exit' 離開。\n")
    
    while True:
        try:
            prompt = input("信眾: ")
            if prompt.strip().lower() in ['exit', 'quit']:
                break
            
            # Assuming agent.run() returns a string or response object
            response = agent.run(prompt)
            print(f"解籤人: {response}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()

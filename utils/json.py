import json

def load_json(path:str) -> dict:
    try:
        with open(path,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print(f"[WARNING] File {path} is corrupt or empty.")
        input("Press Enter key to start with new file: ")
        return {}
    except Exception as e:
        print(f"An unexpected error occurred while loading {path} : {e}")
        return {}

def dump_json(path,data):
    with open(path,"w") as file:
        json.dump(data,file,indent=4)
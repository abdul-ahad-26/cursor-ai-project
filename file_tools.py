import os 
from agents import function_tool

@function_tool(strict_mode=False)
def create_file(file_name: str, folder_name: str = "", content: str= "")-> dict:
    
    if folder_name:
        os.makedirs(folder_name, exist_ok=True)
    
    path = os.path.join(folder_name , file_name)
        
    try:    
        with open(path, "w", encoding="utf-8") as f:
            written = f.write(content)
        return {"ok": True, "path": path, "bytes": written}
    except Exception as e:
        return {"ok": False, "error": f"Could not create folder: {e}"}        
        

import os
import uvicorn

if __name__ == "__main__":
    # Use the hosting platform's port when deployed; keep port 8000 locally.
    port = int(os.environ.get("PORT", "8000"))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)

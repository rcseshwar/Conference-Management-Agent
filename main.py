import uvicorn
import os
from app.main import app

# Config for Cloud Run (PORT 80 or $PORT)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Claim(BaseModel):
    claim: str

@app.post("/verify")
def verify(claim: Claim):
    return {"claim": claim.claim, "verified": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    print("Server running")

# Example request: 
# {"claim": "Patient has diabetes."}

# Output:
{
  "claim": "Patient has diabetes.",
  "verified": true
}
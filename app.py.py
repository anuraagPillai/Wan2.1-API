from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.post("/generate")
async def generate(task: str, prompt: str, size: str = "832*480", ckpt_dir: str = "./ckpt"):
    cmd = [
        "python", "generate.py",
        "--task", task,
        "--prompt", prompt,
        "--size", size,
        "--ckpt_dir", ckpt_dir,
        "--offload_model", "True", "--t5_cpu"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return {"stdout": result.stdout, "stderr": result.stderr}
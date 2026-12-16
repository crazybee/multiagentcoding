from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Agentic Web Game")

_score = 0


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    return HTMLResponse(
        """
<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Agentic Web Game</title>
    <style>
      body {
        font-family: system-ui, sans-serif;
        max-width: 640px;
        margin: 4rem auto;
        text-align: center;
      }
      button { font-size: 1.25rem; padding: 0.75rem 1.25rem; cursor: pointer; }
      #score { font-size: 3rem; }
    </style>
  </head>
  <body>
    <h1>Agentic Web Game</h1>
    <p>点击按钮增加分数</p>
    <div id="score">0</div>
    <button id="increment" type="button">+1</button>
    <script>
      async function refresh() {
        const response = await fetch('/api/score');
        const data = await response.json();
        document.querySelector('#score').textContent = data.score;
      }
      document.querySelector('#increment').addEventListener('click', async () => {
        await fetch('/api/score/increment', { method: 'POST' });
        await refresh();
      });
      refresh();
    </script>
  </body>
</html>
"""
    )


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.get("/api/score")
def score() -> dict[str, int]:
    return {"score": _score}


@app.post("/api/score/increment")
def increment() -> dict[str, int]:
    global _score
    _score += 1
    return {"score": _score}

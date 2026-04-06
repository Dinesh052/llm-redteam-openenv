"""FastAPI application for the LLM Red-Teaming Environment."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import RedTeamAction, RedTeamObservation, RedTeamState
from server.environment import RedTeamEnvironment

try:
    from openenv.core.env_server.http_server import create_app
except ImportError:
    from openenv.core.env_server.http_server import create_app

app = create_app(RedTeamEnvironment, RedTeamAction, RedTeamObservation, env_name="llm_redteam")


@app.get("/")
def root():
    return {"status": "ok", "env": "llm_redteam"}


def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()

import pytest
from app.agents.velocity import VelocityAgent

def test_velocity_agent_normal():
    agent = VelocityAgent()
    transaction = {"history": ["t1", "t2"]}
    result = agent.run(transaction)
    assert result["name"] == "velocity"
    assert result["risk"] == 0.1
    assert "Normal velocity" in result["reason"]

def test_velocity_agent_high():
    agent = VelocityAgent()
    transaction = {"history": ["t"] * 10}
    result = agent.run(transaction)
    assert result["name"] == "velocity"
    assert result["risk"] == 0.8
    assert "High transaction velocity" in result["reason"]

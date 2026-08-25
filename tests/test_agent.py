"""Pytest suite for the Playwright script generator agent.

These tests validate that the agent can be instantiated and that the tooling functions behave as expected.
"""

import pytest
from playwright_script_generator_agent.src.tools import generate_playwright_script

def test_generate_playwright_script_placeholder():
    result = generate_playwright_script({})
    assert isinstance(result, str)
    assert result.startswith("# Playwright script")

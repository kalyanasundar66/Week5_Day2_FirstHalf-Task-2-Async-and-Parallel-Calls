
import pytest

from src.async_client import AsyncOpenAI


@pytest.mark.asyncio
async def test_async_client_import():

    assert AsyncOpenAI is not None


@pytest.mark.asyncio
async def test_empty_question():

    from src.async_client import ask

    with pytest.raises(ValueError):
        await ask("")


@pytest.mark.asyncio
async def test_whitespace_question():

    from src.async_client import ask

    with pytest.raises(ValueError):
        await ask("   ")

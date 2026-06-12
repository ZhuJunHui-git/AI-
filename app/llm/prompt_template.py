"""Prompt templates."""


class PromptTemplate:
    """Placeholder prompt template store."""

    def build(self, name: str, **kwargs) -> str:
        """Build a prompt by name."""
        return name.format(**kwargs)

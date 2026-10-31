"""
map feature configuration.

[tool.splent.config_schema] in pyproject.toml declares every MAP_* key, and
the framework resolves each one into app.config, typed, right after
inject_config: the default, the product's [tool.splent.config], then the
environment. They are bound at runtime: the settings panel (init_feature)
may change them, and its value wins.
"""


def inject_config(app):
    """Nothing to derive: the framework resolves every declared key."""

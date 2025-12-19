"""Reflex configuration for web calculator app."""

import reflex as rx

config = rx.Config(
    app_name="calculator_app",
    frontend_port=3000,
    backend_port=8001,  # Different from FastAPI port (8000)
    disable_plugins=["reflex.plugins.sitemap.SitemapPlugin"],
)

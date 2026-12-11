"""Dedicated helper for the user's WorldNewsIRQ Telegram web source.

This deliberately uses Telegram's public HTTPS web preview (t.me/s/) rather
than the Telegram Bot API, so it can run from GitHub Actions even when the
Telegram app/API is blocked on a local network.
"""

from __future__ import annotations

from pathlib import Path

from scraper.config import SourceConfig, load_config
from scraper.fetcher import build_session, fetch_source_pages_html
from scraper.parser import ParsedPost, parse_channel_pages

WORLDNEWSIRQ_USERNAME = "WorldNewsIRQ"
WORLDNEWSIRQ_URL = f"https://t.me/s/{WORLDNEWSIRQ_USERNAME}"


def fetch_worldnewsirq_posts(
    config_path: Path = Path("config/sources.json"),
    max_posts: int = 100,
) -> list[ParsedPost]:
    """Fetch current WorldNewsIRQ posts, including image/video media.

    The shared fetcher follows Telegram's ``?before=<message_id>`` pagination
    and the shared parser extracts full text, original links, images, videos,
    thumbnails, publication times, and public post URLs.
    """
    app_config = load_config(config_path)
    source = next(
        (item for item in app_config.sources if item.username.lower() == WORLDNEWSIRQ_USERNAME.lower()),
        SourceConfig(
            id="worldnewsirq",
            name="نبض العراق والعالم",
            username=WORLDNEWSIRQ_USERNAME,
            url=WORLDNEWSIRQ_URL,
            category="أخبار عربية وعالمية",
            language="ar",
            enabled=True,
            max_posts=max_posts,
            fetch_interval_minutes=10,
        ),
    )
    with build_session(app_config.defaults) as session:
        pages = fetch_source_pages_html(
            source,
            app_config.defaults,
            session=session,
            max_posts=max_posts,
        )
    return parse_channel_pages(pages, source, max_posts=max_posts)

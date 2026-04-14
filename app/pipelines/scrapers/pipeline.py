import logging

logger = logging.getLogger(__name__)


def run_scraping_pipeline() -> dict:
    """Scrape job sources and persist raw listings (placeholder)."""
    logger.info("run_scraping_pipeline: start")
    logger.info("run_scraping_pipeline: end records=0")
    return {"status": "ok", "records_processed": 0}

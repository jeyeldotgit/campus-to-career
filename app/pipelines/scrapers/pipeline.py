import logging

from app.core.pipeline_io import PipelineRunContext

logger = logging.getLogger(__name__)


def run_scraping_pipeline(ctx: PipelineRunContext | None = None) -> dict:
    """Scrape job sources and persist raw listings (placeholder)."""
    ctx = ctx or PipelineRunContext.default()
    storage = ctx.storage
    logger.info("run_scraping_pipeline: start raw_dir=%s", storage.raw_dir)
    logger.info("run_scraping_pipeline: end records=0")
    return {
        "status": "ok",
        "records_processed": 0,
        "raw_dir": str(storage.raw_dir),
    }

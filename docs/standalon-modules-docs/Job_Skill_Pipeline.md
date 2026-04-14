# Job Skill Extraction Pipeline

A comprehensive pipeline for extracting and normalizing technical skills from job postings using Google's Gemini AI, designed for efficient batch processing and cost optimization.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## Overview

This pipeline processes job posting data to extract technical skills, normalize them against a predefined taxonomy, and output structured CSV data. Key features include:

- **Batch Processing**: Groups multiple job postings into single Gemini API calls to reduce costs
- **Async Operations**: Uses Python asyncio for concurrent processing
- **Skill Normalization**: Maps extracted skills to standardized categories
- **Usage Logging**: Tracks API token consumption for cost monitoring
- **Dry Run Mode**: Test extraction without saving results
- **Fallback Handling**: Graceful degradation when API limits are reached

### Use Cases

- Job market analysis
- Skills gap identification
- Recruitment analytics
- Career development insights

## Architecture

```
data/raw/ → pipeline/ → data/processed/
     ↓           ↓           ↓
jobstreet_live_ph.csv → loader → extracted_skills.csv
                        ↓
                   preprocess
                        ↓
                   extractor (Gemini API)
                        ↓
                   normalizer (taxonomy)
                        ↓
                   aggregator (optional)
```

### Core Components

- **`main.py`**: Pipeline orchestration and CLI interface
- **`pipeline/loader.py`**: Data loading and validation
- **`pipeline/preprocess.py`**: Text cleaning and preparation
- **`pipeline/extractor.py`**: Gemini API integration for skill extraction
- **`pipeline/normalizer.py`**: Skill mapping against taxonomy
- **`pipeline/aggregator.py`**: Result aggregation (future use)
- **`utils/config.py`**: Configuration and API client setup
- **`utils/logger.py`**: Logging utilities with usage tracking

### Data Flow

1. **Load**: Read raw job data from CSV files
2. **Validate**: Ensure required columns exist
3. **Batch**: Split data into configurable batch sizes
4. **Preprocess**: Clean and normalize job text
5. **Extract**: Use Gemini AI to extract skills in bulk
6. **Normalize**: Map skills to taxonomy categories
7. **Output**: Save structured results to CSV

## Prerequisites

- Python 3.11+
- Google Gemini API key
- Virtual environment (recommended)

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

## Configuration

### Environment Variables

Create a `.env` file with:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

### Taxonomy Customization

The skill taxonomy is defined in `taxonomy/skills.json`. Each skill maps to an array of possible variations:

```json
{
  "React": ["react", "react.js", "reactjs"],
  "Python": ["python", "py"]
}
```

To add new skills:
1. Edit `taxonomy/skills.json`
2. Add the canonical skill name as key
3. List common variations as array values

### Batch Size Tuning

Adjust `DEFAULT_BATCH_SIZE` in `main.py` (default: 50) based on:
- API rate limits
- Memory constraints
- Cost optimization goals

## Usage

### Basic Execution

```bash
python main.py
```

Processes all jobs in `data/raw/` with default batch size (50) and saves results to `data/processed/extracted_skills.csv`.

### Command Line Options

```bash
python main.py [OPTIONS]
```

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--dry-run` | flag | False | Log extracted skills without saving CSV |
| `--batch-size` | int | 50 | Number of jobs per Gemini API call |

### Examples

**Dry run with small batches**:
```bash
python main.py --dry-run --batch-size 5
```

**Production run with large batches**:
```bash
python main.py --batch-size 100
```

### Output Format

The processed CSV contains:

| Column | Type | Description |
|--------|------|-------------|
| `posting_id` | string | Unique job posting identifier |
| `skills` | JSON string | Array of normalized skill objects |
| `role` | string | Extracted job role |
| `experience_level` | string | Experience level requirement |

Skill objects format:
```json
{
  "skill": "Python",
  "category": "Programming Languages"
}
```

## API Reference

### Core Functions

#### `main.run_pipeline(dry_run: bool, batch_size: int)`

Main pipeline orchestrator.

**Parameters:**
- `dry_run` (bool): If True, logs results instead of saving CSV
- `batch_size` (int): Jobs per API call

#### `extractor.extract_job_info_bulk(job_texts: list[str]) -> list[dict]`

Extracts skills from multiple job texts in one API call.

**Parameters:**
- `job_texts` (list[str]): List of cleaned job descriptions

**Returns:**
- List of dictionaries with `skills`, `role`, `experience_level`

#### `normalizer.normalize_skills(skills: list[dict]) -> list[dict]`

Maps extracted skills to taxonomy categories.

**Parameters:**
- `skills` (list[dict]): Raw skill objects from extraction

**Returns:**
- Skills with added `category` field

### Utility Functions

#### `logger.generate_and_log(prompt: str, model: str = "gemini-2.0-flash") -> str`

Makes Gemini API call with usage logging.

**Parameters:**
- `prompt` (str): Input prompt
- `model` (str): Gemini model to use

**Returns:**
- Response text

**Logs:** Token usage (prompt, response, total)

## Testing

Run the test suite:

```bash
python -m pytest tests/
```

### Test Coverage

- `test_extractor.py`: API integration and bulk processing
- `test_normalizer.py`: Taxonomy mapping and normalization

### Mock Data

Tests use mock responses to avoid API calls. For integration testing with real API:

```bash
# Ensure GEMINI_API_KEY is set
python -m pytest tests/ --no-cov
```

## Troubleshooting

### Common Issues

**API Quota Exceeded**
```
⚠️  API quota exceeded. Using mock data for testing...
```
- Check your Gemini API usage dashboard
- Reduce batch size or add delays
- Upgrade API plan if needed

**Invalid Taxonomy**
```
ValueError: Skill 'xyz' not found in taxonomy
```
- Add missing skills to `taxonomy/skills.json`
- Check for typos in skill names

**Memory Issues**
- Reduce `batch_size` parameter
- Process data in smaller chunks
- Monitor system resources

### Logging

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Performance Tuning

- **Batch Size**: Larger batches = fewer API calls but higher latency
- **Concurrency**: Adjust asyncio thread pool size in `extractor.py`
- **Caching**: Consider local caching for repeated job texts

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

### Code Style

- Follow PEP 8
- Use type hints
- Add docstrings to functions
- Keep functions focused and testable

### Adding New Features

1. **Taxonomy Updates**: Modify `taxonomy/skills.json`
2. **New Extractors**: Implement in `pipeline/extractor.py`
3. **Data Sources**: Add loaders in `pipeline/loader.py`
4. **Output Formats**: Extend `main.py` or add new modules

## License

[Add license information here]

## Changelog

### v1.0.0
- Initial release with batch processing
- Gemini API integration
- Taxonomy-based normalization
- Async processing support
- Usage logging and monitoring
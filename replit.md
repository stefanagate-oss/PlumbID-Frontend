# PlumbID API

## Overview
PlumbID API is a Python REST API that helps tradespeople and homeowners quickly identify plumbing parts. It reads data from a Google Sheets CSV link and provides search functionality by part name, brand, or MPN (Manufacturer Part Number).

**Purpose**: Enable fast, flexible searching of plumbing parts inventory  
**Current State**: Initial implementation complete, ready for testing  
**Created**: October 31, 2025

## Recent Changes
- **Oct 31, 2025**: Updated search columns
  - Updated search to use new column names: part_name, brand, mpn, category, description, compatible_models
  - Enhanced search capabilities to cover more fields
- **Oct 31, 2025**: Initial project setup
  - Created Flask REST API with search functionality
  - Implemented CSV data fetching from Google Sheets
  - Added endpoints: `/`, `/health`, `/search`, `/refresh`
  - Configured Python 3.11 environment with Flask, pandas, requests, flask-cors

## Project Architecture

### Tech Stack
- **Runtime**: Python 3.11
- **Web Framework**: Flask 3.1.2
- **Data Processing**: pandas 2.3.3
- **HTTP Requests**: requests 2.32.5
- **CORS Support**: flask-cors 6.0.1

### File Structure
```
/
├── main.py              # Main Flask application
├── replit.md            # Project documentation (this file)
├── .gitignore           # Python-specific git ignore patterns
├── pyproject.toml       # Python dependencies configuration
└── uv.lock              # Dependency lock file
```

### API Endpoints

#### `GET /`
Returns API information and available endpoints.

#### `GET /health`
Health check endpoint showing:
- API status
- Data load status
- Last data fetch time
- Total parts count

#### `GET /search?q=<query>&by=<field>`
Search for plumbing parts.
- **Parameters**:
  - `q` (required): Search query string
  - `by` (optional): Search field - `all` (default), `part_name`, `brand`, `mpn`, `category`, `description`, or `compatible_models`
- **Returns**: JSON with matching parts

#### `POST /refresh`
Manually refresh data from Google Sheets CSV.

### Environment Variables
- `GOOGLE_SHEET_CSV_URL`: URL to the Google Sheets CSV export (required)

### Key Features
- Case-insensitive partial matching
- Search across multiple fields (part_name, brand, mpn, category, description, compatible_models)
- Automatic data loading on startup
- Manual refresh capability
- Comprehensive error handling

## Setup Instructions

1. **Set Environment Variable**:
   Add your Google Sheets CSV URL:
   ```
   GOOGLE_SHEET_CSV_URL=https://docs.google.com/spreadsheets/d/.../export?format=csv
   ```

2. **Run the API**:
   The workflow will automatically start the Flask server on port 5000.

3. **Test the API**:
   - Health check: `GET http://localhost:5000/health`
   - Search example: `GET http://localhost:5000/search?q=valve&by=part_name`

## Expected CSV Format
The Google Sheets CSV should have columns (case-insensitive):
- `part_name` - Part name/description
- `brand` - Manufacturer/brand name
- `mpn` - Manufacturer Part Number
- `category` - Part category
- `description` - Detailed part description
- `compatible_models` - Compatible plumbing models

Additional columns are supported and will be included in search results.

## User Preferences
None specified yet.

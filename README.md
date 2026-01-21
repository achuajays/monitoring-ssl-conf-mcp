# SSL Checker MCP Server

This is a Model Context Protocol (MCP) server that provides a tool to check SSL certificates for domains using the RapidAPI Check SSL service.

## Features

-   **Check SSL**: Verifies the SSL certificate of a specified domain.

## Setup

1.  **Prerequisites**: Ensure you have `uv` installed.
2.  **Environment Variables**: The project uses a `.env` file to store the RapidAPI key.
    ```env
    RAPIDAPI_KEY=your_rapidapi_key
    RAPIDAPI_HOST=check-ssl.p.rapidapi.com
    ```
    *(Note: A default key is provided in the included `.env` file)*

## Architecture

```mermaid
graph TD
    User[User / Client] -->|"Request: check_ssl(domain)"| MCP[MCP Server]
    MCP -->|"Read .env"| Env[.env File]
    MCP -->|"HTTPS GET Request"| RapidAPI[RapidAPI: check-ssl]
    RapidAPI -->|"JSON Response"| MCP
    MCP -->|"Result String"| User
```

## Usage

To run the server in development mode:

```bash
uv run mcp dev server.py
```

## Tool: `check_ssl`

Checks the SSL status of a domain.

-   **Input**: `domain` (string) - e.g., "google.com"
-   **Output**: JSON string with SSL details.

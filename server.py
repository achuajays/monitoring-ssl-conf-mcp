import http.client
import os
import json
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("ssl-checker")

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST")

@mcp.tool()
def check_ssl(domain: str) -> str:
    """
    Check the SSL certificate status for a given domain using the RapidAPI Check SSL service.
    
    Args:
        domain (str): The domain to check (e.g., "amazon.com").
        
    Returns:
        str: The JSON response from the API containing SSL certificate details.
    """
    conn = http.client.HTTPSConnection(RAPIDAPI_HOST)

    headers = {
        'x-rapidapi-key': RAPIDAPI_KEY,
        'x-rapidapi-host': RAPIDAPI_HOST
    }

    # Ensure the domain is properly formatted for the query
    # The API expects just the domain name, not a full URL
    clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]

    conn.request("GET", f"/sslcheck?domain={clean_domain}", headers=headers)

    res = conn.getresponse()
    data = res.read()
    
    return data.decode("utf-8")

if __name__ == "__main__":
    mcp.run()

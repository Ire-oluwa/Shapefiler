# Import Libraries

import pandas as pd
import geopandas as gpd
import requests, zipfile, io
import os

# download function
def download_shapefile(url: str, outputPath: str, newFolderName: str):
    """
    Download and extract a shapefile zip from a URL.
    
    Parameters:
    url (str): Download URL
    outputPath (str): Base directory for extraction
    newFolderName (str): Name of folder to create/extract into
    
    Returns:
    bool: True if successful, False otherwise
    """
    try:
        # Create folder for shapefile if not available
        shapefileFolder = os.path.join(outputPath, newFolderName)
        os.makedirs(shapefileFolder, exist_ok=True)

        # Download the file with timeout
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # This will raise an exception for bad status codes

        # Extract the zipped file directly from memory
        with zipfile.ZipFile(io.BytesIO(response.content)) as zippedFile:
            zippedFile.extractall(shapefileFolder)
        
        print("Shapefile successfully downloaded and extracted 👍")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Download error: {e} ⚠")
        return False
    except zipfile.BadZipFile:
        print("Error: Downloaded file is not a valid ZIP file ⚠")
        return False
    except Exception as e:
        print(f"Unexpected error: {e} ⚠")
        return False
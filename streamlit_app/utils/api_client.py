import requests
import sys
import os

# Ensure config is always importable regardless of working directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st

try:
    from config import API_BASE_URL
except ImportError:
    API_BASE_URL = "http://127.0.0.1:8000"


def get(endpoint: str, params: dict = None):
    try:
        res = requests.get(f"{API_BASE_URL}{endpoint}", params=params, timeout=60)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend. Make sure uvicorn is running: `uvicorn app.main:app --reload`")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return None


def post(endpoint: str, json: dict = None, params: dict = None, files=None, data=None):
    try:
        res = requests.post(
            f"{API_BASE_URL}{endpoint}",
            json=json,
            params=params,
            files=files,
            data=data,
            timeout=120
        )
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend. Make sure uvicorn is running: `uvicorn app.main:app --reload`")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return None


def put(endpoint: str, json: dict = None, params: dict = None):
    try:
        res = requests.put(f"{API_BASE_URL}{endpoint}", json=json, params=params, timeout=60)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return None


def delete(endpoint: str):
    try:
        res = requests.delete(f"{API_BASE_URL}{endpoint}", timeout=60)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return None


def patch(endpoint: str, params: dict = None):
    try:
        res = requests.patch(f"{API_BASE_URL}{endpoint}", params=params, timeout=60)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error {e.response.status_code}: {e.response.text}")
        return None
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return None

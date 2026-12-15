import sys
import importlib

# Test 1: Python version
def test_python_version():
    """python version should be 3.10 or more than that."""
    major, minor = sys.version_info[:2]
    assert major == 3, f"Python 3 require, found: {sys.version}"
    assert minor >= 10, f"Python >= 3.10 require, found: {sys.version}"
    print(f"\n✅ Python version: {sys.version.split()[0]}")


# Test 2: Are Required libraries importing??
def test_imports():
    required = [
        "numpy",
        "pandas",
        "matplotlib",
        "seaborn",
        "scipy",
        "statsmodels",
        "pmdarima",
        "sklearn",
        "tensorflow",
        "shap",
        "streamlit",
        "plotly",
        "requests",
        "pytest",
    ]
    failed = []
    for lib in required:
        try:
            importlib.import_module(lib)
        except ImportError as e:
            failed.append(f"{lib} ({e})")

    assert not failed, f"These libraries are missing:\n  - " + "\n  - ".join(failed)
    print(f"\n✅ All {len(required)} libraries have imported.")


# Test 3: Version compatibility
def test_versions():
    import numpy as np
    import pandas as pd
    import tensorflow as tf

    np_major, np_minor = map(int, np.__version__.split(".")[:2])
    assert (np_major, np_minor) >= (1, 24), f"numpy >= 1.24 require, found: {np.__version__}"

    pd_major, pd_minor = map(int, pd.__version__.split(".")[:2])
    assert (pd_major, pd_minor) >= (2, 0), f"pandas >= 2.0 require, found: {pd.__version__}"

    tf_major, tf_minor = map(int, tf.__version__.split(".")[:2])
    assert (tf_major, tf_minor) >= (2, 15), f"tensorflow >= 2.15 require, found: {tf.__version__}"

    print(f"\n✅ Versions OK | numpy={np.__version__} | pandas={pd.__version__} | tf={tf.__version__}")


# Test 4: does config.py load properly?
def test_config_loads():
    import config

    assert hasattr(config, "LATITUDE"), "There is missing LATTITUDE in config"
    assert hasattr(config, "LONGITUDE"), "There is missing LONGITUDE in config"
    assert hasattr(config, "NASA_PARAMS"), "There is NASA_PARAMS in config"
    assert len(config.NASA_PARAMS) == 6, f"6 NASA params require, found: {len(config.NASA_PARAMS)}"

    assert config.LATITUDE == 33.68, "Islamabad latitude = wrong"
    assert config.LONGITUDE == 73.04, "Islamabad longitude = wrong"

    print(f"\n✅ config.py loaded | Lat={config.LATITUDE} Lon={config.LONGITUDE}")


# Test 5: does exist Folder structure?
def test_folder_structure():
    import config

    required_dirs = [
        config.DATA_RAW,
        config.DATA_PROCESSED,
        config.PLOTS_DIR,
        config.REPORTS_DIR,
        config.CONFIGS_DIR,
    ]
    missing = [str(d) for d in required_dirs if not d.exists()]
    assert not missing, f"Missing folders:\n  - " + "\n  - ".join(missing)

    print(f"\n✅ All folders are present.")


# Test 6: TensorFlow GPU availability (informational, not failure)
def test_tensorflow_gpu_info():
    import tensorflow as tf

    gpus = tf.config.list_physical_devices("GPU")
    if gpus:
        print(f"\n✅ GPU available: {len(gpus)} GPU(s)")
    else:
        print("\nℹ️ GPU not found — will train on CPU (slower but works)")


if __name__ == "__main__":
    print("=" * 60)
    print("SOLAR FORECAST PROJECT — ENVIRONMENT CHECK")
    print("=" * 60)
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
            except AssertionError as e:
                print(f"\n❌ {name} FAILED: {e}")
            except Exception as e:
                print(f"\n💥 {name} ERROR: {type(e).__name__}: {e}")
    print("\n" + "=" * 60)
    print("If there is no error so we can start working 🚀")
    print("=" * 60)
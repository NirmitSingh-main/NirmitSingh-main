<div align="center">

<img src="assets/header.svg" width="100%" alt="Nirmit Singh — B.Tech CSE Student at VIT-AP University, focused on AI/ML, Quantum Computing, Signal Processing, and Scientific Systems" />

<br/><br/>

**[GitHub](https://github.com/NirmitSingh-main)** &nbsp;&middot;&nbsp; **[LinkedIn](https://www.linkedin.com/in/nirmitsingh25)** &nbsp;&middot;&nbsp; **[Email](mailto:singhnirmit25@gmail.com)** &nbsp;&middot;&nbsp; **VIT-AP University &middot; Lucknow / Amravati, India**

</div>

---

## About

<table>
<tr>
<td width="110" align="center" valign="middle">
  <a href="https://github.com/NirmitSingh-main">
    <img src="https://avatars.githubusercontent.com/u/229003896?v=4&s=180" width="88" alt="Nirmit Singh — GitHub Profile Avatar" />
  </a>
</td>
<td valign="middle">

I am a **B.Tech Computer Science Engineering** undergraduate at **VIT-AP University** working at the intersection of **artificial intelligence, quantum computing, physics-driven modeling, and high-performance computing**.

I enjoy taking complex mathematical and theoretical ideas—spectral transforms, orbital mechanics, variational quantum circuits—and translating them into modular software pipelines, analytical tools, and open-source systems.

- **Academic Focus:** B.Tech CSE @ VIT-AP University (`Lucknow` / `Amravati, India`)
- **Engineering Approach:** Research-driven systems combining classical ML/DL, signal processing, and scientific computation
- **Open Source:** Building reproducible pipelines and exploring community scientific & cloud-native codebases

</td>
</tr>
</table>

---

## Focus Areas

<div align="center">
  <img src="assets/domains.svg" width="100%" alt="Core Focus Areas: AI and Machine Learning, Quantum Computing and QML, Scientific Computing, HPC and GPU Programming, Computer Vision, and Open Source Engineering" />
</div>

- **AI & Machine Learning:** Classical ML ensembles, anomaly detection, multimodal sensor fusion, and retrieval-augmented decision pipelines.
- **Quantum Computing & QML:** Exploring parameterized quantum circuits and hybrid classical-quantum neural architectures with PennyLane and Qiskit.
- **Scientific Computing & Physics:** Digital signal processing (`.IQ`/`.WAV`, MFCC, wavelets), orbital closest-approach modeling, and energy system digital twins.
- **HPC & GPU Programming:** CUDA-backed PyTorch workflows, vectorized numerical pipelines, and compute-efficient scientific code.
- **Computer Vision & Deep Learning:** Infrared thermal pattern analysis, optical aberration classification, and vision-based perception systems.
- **Open Source Engineering:** Modular FastAPI/TypeScript architectures, automated testing (`pytest`), and studying domain-specific OSS ecosystems.

---

## Research & Technical Trajectory

<div align="center">
  <img src="assets/research-map.svg" width="100%" alt="Research and Engineering Trajectory: Implemented Systems, Prototypes and Collaboration, and Ongoing Research Interests" />
</div>

| Area | Current Status | Grounding / Exploration |
| :--- | :--- | :--- |
| **Digital Signal & Acoustic ML** | Implemented Systems | `.IQ` / `.WAV` signal extraction (`SYNAPS`) and MFCC deepfake detection (`audio-deepfake-detection`) |
| **Physics-Informed & Multimodal AI** | Implemented System | Telemetry, IR, wavelet, and orbital conjunction fusion (`CONFLUX-`) |
| **Energy & Grid Simulation** | Implemented Prototype | Solar forecasting & dispatch digital twin (`ai-renewable-grid`) |
| **Quantum Machine Learning (QML)** | Early-Stage Framework | Hybrid CNN/LSTM + QNN exploration on Kepler light curves (`Project-ExoVision`, initialized) |
| **GPU / CUDA & Scientific Compute** | Ongoing Exploration | CUDA PyTorch workflows in `SYNAPS`; studying Fortran/Python astrophysics code (`reltrans`) |

---

## Featured Projects

### 1. [`SYNAPS`](https://github.com/NirmitSingh-main/SYNAPS) — Automated Signal Intelligence & Parameter Extraction
> **Problem:** Raw RF in-phase/quadrature (`.IQ`) and acoustic (`.WAV`) captures require multi-stage DSP transformation before ML models can reliably extract modulation and signal parameters.

- **Architecture & Engineering:** End-to-end signal processing and inference stack spanning `dsp/`, `signal_processing/`, `ai/`, `fusion/`, `backend/` (FastAPI/Uvicorn), `frontend/` (TypeScript), and `tests/` (`pytest`, `httpx`).
- **Key Technologies:** `Python` · `PyTorch` *(CUDA-ready)* · `SciPy` · `NumPy` · `Pandas` · `FastAPI` · `TypeScript` · `PLpgSQL`
- **Repository:** [`github.com/NirmitSingh-main/SYNAPS`](https://github.com/NirmitSingh-main/SYNAPS) *(4 forks)*

<div align="center">
  <img src="assets/projects/synaps.svg" width="100%" alt="SYNAPS pipeline: IQ and WAV signals through SciPy/NumPy DSP extraction, PyTorch inference and fusion, and FastAPI/TypeScript interface" />
</div>

---

### 2. [`CONFLUX-`](https://github.com/NirmitSingh-main/CONFLUX-) — Multimodal AI for Real-Time Space Mission Intelligence
> **Problem:** Subtle anomalies during spacecraft operations often span multiple isolated subsystems—telemetry drift, thermal hotspots, optical degradation, orbital proximity, and space weather—rather than crossing a single threshold.

- **Architecture & Engineering:** Deterministic multimodal fusion engine combining Isolation Forest telemetry anomaly detection, OpenCV infrared hotspot analysis, `PyWavelets` multi-scale wavefront decomposition, linear closest-approach orbital conjunction geometry, and a `pypdf` mission-knowledge RAG pipeline backed by SQLAlchemy/FastAPI and a React/TypeScript/COBE 3D globe UI. *(Developed with assistance from IBM Bob.)*
- **Key Technologies:** `Python` · `TypeScript` · `FastAPI` · `scikit-learn` · `PyWavelets` · `OpenCV` · `SQLAlchemy` · `React` · `Tailwind CSS`
- **Repository:** [`github.com/NirmitSingh-main/CONFLUX-`](https://github.com/NirmitSingh-main/CONFLUX-)

<div align="center">
  <img src="assets/projects/conflux.svg" width="100%" alt="CONFLUX architecture: 5 space sensing modalities into Isolation Forest, OpenCV, and PyWavelets engines, deterministic fusion with RAG, and React 3D decision console" />
</div>

---

### 3. [`audio-deepfake-detection`](https://github.com/NirmitSingh-main/audio-deepfake-detection) — MFCC Acoustic Spoofing Classifier
> **Problem:** Distinguishing synthetic or manipulated speech from bonafide human speech requires extracting perceptually grounded spectral features and systematically benchmarking classical and neural classifiers.

- **Architecture & Engineering:** Extracts MFCC features with `librosa` on the **ASVspoof 2019 Logical Access (LA)** benchmark, benchmarks SVM, Random Forest, Logistic Regression, Gaussian Naive Bayes, Gradient Boosting, ANN, and XGBoost via `config.yaml` pipelines, and exposes inference through a FastAPI backend.
- **Key Technologies:** `Python` · `Librosa` · `scikit-learn` · `NumPy` · `Pandas` · `FastAPI` · `Jupyter Notebook`
- **Repository:** [`github.com/NirmitSingh-main/audio-deepfake-detection`](https://github.com/NirmitSingh-main/audio-deepfake-detection)

<div align="center">
  <img src="assets/projects/deepfake.svg" width="100%" alt="Audio Deepfake Detection workflow: ASVspoof 2019 LA dataset to Librosa MFCC extraction, multi-classifier comparison, and FastAPI inference" />
</div>

---

### 4. [`ai-renewable-grid`](https://github.com/NirmitSingh-main/ai-renewable-grid) — Solar Smart Grid Digital Twin & Optimizer
> **Problem:** Integrating intermittent solar generation into city-scale electricity demand requires short-horizon generation forecasting paired with real-time load allocation simulation.

- **Architecture & Engineering:** Built for the Energy Conservation Week Hackathon; pairs a `RandomForestRegressor` solar generation endpoint (`POST /predict-solar` using irradiation, ambient, and module temperature) with demand simulation, energy distribution optimization, and a Chart.js control dashboard.
- **Key Technologies:** `Python` · `scikit-learn` · `FastAPI` · `Uvicorn` · `Pandas` · `NumPy` · `JavaScript` · `Chart.js`
- **Repository:** [`github.com/NirmitSingh-main/ai-renewable-grid`](https://github.com/NirmitSingh-main/ai-renewable-grid) *(2 forks)*

<div align="center">
  <img src="assets/projects/grid.svg" width="100%" alt="AI Renewable Smart Grid architecture: weather inputs to RandomForestRegressor forecast, demand and dispatch optimizer, and FastAPI Chart.js digital twin" />
</div>

---

### Collaborative Projects, Early-Stage Research & Explored Codebases

| Repository | Scope & Status | Problem / Domain | Key Technologies |
| :--- | :--- | :--- | :--- |
| [`SmartVeriRank`](https://github.com/NirmitSingh-main/SmartVeriRank) | Collaborative (Fork) | Parses RTL simulation logs, extracts structured error events, and ranks hardware verification failures by impact | `Python` · `SystemVerilog` · `Verilog` |
| [`AstroG`](https://github.com/NirmitSingh-main/AstroG) | Collaborative (Fork) | Web-backed space and orbital tracking interface (`AstroGuard`) with FastAPI and OpenCV support | `Python` · `FastAPI` · `OpenCV` · `JavaScript` |
| [`Project-ExoVision`](https://github.com/NirmitSingh-main/Project-ExoVision) | Early-Stage Research Framework *(Initialized)* | Planned hybrid classical CNN/LSTM + PennyLane/Qiskit QNN pipeline for NASA Kepler exoplanet transit light curves | `Python` · `PyTorch` · `PennyLane` · `Qiskit` |
| [`reltrans`](https://github.com/NirmitSingh-main/reltrans) · [`meshery`](https://github.com/NirmitSingh-main/meshery) | Explored Open-Source Forks | Studying Fortran/Python X-ray reverberation black hole modeling (`reltrans`) and CNCF cloud-native architecture (`meshery`) | `Fortran` · `Go` · `TypeScript` · `Python` |

---

## Technical Toolkit

| Domain | Verified Tools & Frameworks |
| :--- | :--- |
| **Languages** | `Python` · `TypeScript` · `JavaScript` · `C++` · `Java` · `SQL / PLpgSQL` · `R` · `SystemVerilog / Verilog` · `MATLAB` |
| **Machine Learning & Vision** | `PyTorch` · `scikit-learn` · `TensorFlow` · `OpenCV` · `Librosa` · `XGBoost` |
| **Scientific Computing & DSP** | `NumPy` · `SciPy` · `Pandas` · `Matplotlib` · `PyWavelets` · `.IQ / .WAV Signal Processing` |
| **Quantum Computing** *(Exploring)* | `PennyLane` · `Qiskit` |
| **Web, APIs & Interfaces** | `FastAPI` · `Uvicorn` · `React` · `Node.js` · `Express` · `SQLAlchemy` · `Streamlit` · `Chart.js` |
| **Systems, HPC & Tooling** | `CUDA PyTorch Workflows` · `Docker` · `Linux` · `Git` · `pytest` · `MySQL` · `MongoDB` · `ESP32` |

---

## GitHub Activity

<div align="center">
  <img src="assets/activity-telemetry.svg" width="100%" alt="Verified GitHub activity snapshot (Dec 2025 to Dec 2026): 350 contributions across 101 active days and non-fork codebase language breakdown" />
</div>

- **Live Telemetry:** Scroll down to GitHub's native contribution calendar on [`github.com/NirmitSingh-main`](https://github.com/NirmitSingh-main) for real-time daily commit and PR activity.
- **Snapshot Note:** The chart above is generated locally from verified public profile metrics (`350` contributions across `101` active days from Dec 2025 to Dec 2026; `1.65 MB` across original non-fork repositories) with zero external stats API dependencies.

---

## Contact

- **GitHub:** [`github.com/NirmitSingh-main`](https://github.com/NirmitSingh-main)
- **LinkedIn:** [`linkedin.com/in/nirmitsingh25`](https://www.linkedin.com/in/nirmitsingh25)
- **Email:** [`singhnirmit25@gmail.com`](mailto:singhnirmit25@gmail.com)

<div align="center">

*Driven by mathematical curiosity, grounded in systems engineering.*

</div>

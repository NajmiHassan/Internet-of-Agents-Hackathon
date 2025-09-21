# 🧬 Virtual Biology Lab

AI-powered virtual biology experiments using multi-agent workflows. This project simulates biological experiments, analyzes data, and generates full scientific reports — all without needing a physical lab.

---

## 📖 Overview

The **Virtual Biology Lab** uses [CrewAI](https://github.com/joaomdmoura/crewai) to orchestrate a team of five AI agents. Each agent specializes in a different stage of the scientific process:

| Agent                | Role                             | Function                                        |
| -------------------- | -------------------------------- | ----------------------------------------------- |
| Protocol Reader      | Reads experimental protocols     | Extracts key steps, parameters, and conditions  |
| Virtual Experimenter | Simulates biological experiments | Generates realistic synthetic data              |
| Data Collector       | Organizes experimental data      | Creates clean, structured datasets              |
| Data Analyst         | Performs analysis                | Statistical tests, plots, and figures           |
| Report Writer        | Generates scientific reports     | Summaries, interpretations, and recommendations |

This system is ideal for students, small labs, or startups who want to test ideas quickly without expensive wet-lab work.

---

## 🚀 Features

* Sequential multi-agent workflow
* Pre-built experiment templates (drug screening, protein purification, PCR optimization, cell counting, etc.)
* AI-generated data and full reports
* Custom experiments via text input
* Extensible to new agent roles or experiment types

---

## 🛠️ Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/yourusername/virtual-biology-lab.git
cd virtual-biology-lab
pip install -r requirements.txt
```

---

## 🔑 API Keys

The lab can run on **Gemini**, **Mistral**, **Groq**, or **local Ollama** models. We used Mistral Small model.

Set your API keys in a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_key_here
SERPER_API_KEY=your_key_here
```

---

## ▶️ Running Experiments

### Interactive Mode

```bash
python example_experiments.py
```

This lists available experiments. Type one of the options (for example `drug_screening`) to start.

### Streamlit Frontend

```bash
streamlit run streamlit_app.py
```

This launches an easy-to-use web interface for running experiments.

---

## 📝 Sample Experiments

Examples you can paste into the input field:

* Test antibiotic resistance in bacteria
* Determine optimal pH for lysozyme enzyme activity
* Compare HeLa cell viability when treated with compound ABC-456 at 10, 50, 100 μM for 24 hours
* Optimize PCR conditions for 500 bp gene amplification at 55, 60, 65°C

---

## 📂 Project Structure

```
virtual_bio_lab/
├── virtual_bio_lab.py      # Main agent orchestration
├── example_experiments.py  # Sample experiment runner
├── streamlit_app.py        # Streamlit UI
├── requirements.txt        # Dependencies
├── .env                    # API keys
└── results/                # Auto-generated plots and reports
```

---

## 📊 Outputs

The system generates:

* Raw and processed datasets (`.csv` and `.xlsx`)
* Data dictionaries and metadata files

---

## 🤝 Contributing

Pull requests and new experiment templates are welcome. Please open an issue first to discuss what you would like to change.

---

## 📜 License

MIT License.

---

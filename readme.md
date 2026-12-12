# IST356 Project

This project is for IST356: Programming Techs for Data Analytics. It takes an output file of genomic bin data from the AMOeBA-ME pipeline and cleans/filters it based on user input, in order to return summary statistics of meaningful benchmarks and visualizations of bins for quality control monitoring. It splits eukaryotic bins based off of GVClass taxonomy, and bacterial bins based off of GTDB-Tk taxonomy.

## Getting Started
1. Fork this repository to your own GitHub account.
2. Open your fork in a GitHub Codespace, or clone it and choose **Reopen in Container** in VS Code (you need Docker Desktop).
3. In the terminal, type 
```bash
streamlit run code/project.py
```
to launch the streamlit application. It may open in VSCode or your default browser, be sure to direct it to an open local port.

Alternatively, from the VS Code **Run and Debug** panel, open a file and choose:

- **Streamlit Run: Current File** runs the open file as a Streamlit app.

## Data Sources

Default input files (incendi/vanella) are output files run throught the AMOeBA-ME pipeline (found in another one of my repositories), from samples collected and cultured by the Oliverio Lab at Syracuse University.

## AI Use Statement

AI (The agent in VSCode) was used only to generate data to build tests around and debug errors. 
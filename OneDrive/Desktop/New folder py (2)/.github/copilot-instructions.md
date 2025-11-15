<!--
Repository: dashboard
Purpose: Guidance for AI coding agents to be immediately productive in this repo.
Conventions are discoverable from README.md, profit_analysis.ipynb and requirements.txt.
-->

# Copilot instructions (project-specific)

This repository is a small data-analysis dashboard implemented as a Jupyter Notebook. The notebook `profit_analysis.ipynb` is the primary artifact; code in `h.py` is currently unused/empty. Use the notebook as the authoritative source for data flows, column names and visualization logic.

Key facts for edits and suggestions

- Primary entrypoint: `profit_analysis.ipynb` (run in Jupyter). The README shows the developer workflow: `pip install -r requirements.txt` then `jupyter notebook profit_analysis.ipynb`.
- Dependencies: listed in `requirements.txt` (pandas, numpy, plotly, jupyter, ipykernel). Respect these versions when adding or upgrading packages.
- Deterministic demo data: the notebook seeds RNG with `np.random.seed(42)` and builds `df` using columns:
  - `Product`, `Sales_Price_Per_Unit`, `Number_of_Products_Sold`, `Cost_Per_Unit`
  - derived columns: `Total_Sales`, `Total_Cost`, `Profit`, `Profit_Margin_%`
  Keep the derived column names stable when changing calculations or outputs; other notebook cells expect these exact names.
- Export path: the notebook writes results to `profit_analysis_results.csv`. If you change the filename or relative path, update README and any downstream references.

Patterns and small examples to follow

- Visualizations use Plotly (plotly.graph_objects, plotly.express). Add traces following the existing pattern using `make_subplots` and `fig.add_trace(...)`.
- Formatting: the notebook prefers f-strings and `DataFrame.apply` for currency/percent formatting (see `summary_df` cell). When changing presentation formatting, maintain the unformatted numeric columns for computation and create separate formatted views for display only.
- Code style: the notebook uses top-level cells (not modules). If you extract functions, prefer small utility functions and import them into the notebook. If you add Python modules, put them at repo root and document imports in the notebook.

Developer workflows and checks

- Local run: create/activate a virtualenv, then `pip install -r requirements.txt`. Launch Jupyter and run all cells. Prefer running the notebook interactively to validate plotly figures.
- Reproducibility: maintain the random seed in demo data for stable outputs used by examples/screenshots.
- Tests/CI: none present. Avoid adding heavy test infra for small notebook-only edits. If you add code in `h.py` or new modules, include a minimal pytest test that imports the function and checks a small numeric result.

When proposing changes

- Be explicit about what changes in the notebook will affect (e.g., column renames, new dependencies, exported files). Update `README.md` accordingly.
- For visual changes, provide a short before/after description and include the modified code cell (or new helper module) as a patch suggestion rather than editing many cells at once.

Examples (copyable snippets)

- Run the project locally:
  ```powershell
  pip install -r requirements.txt
  jupyter notebook profit_analysis.ipynb
  ```
- Keep column names when computing profit:
  ```python
  df['Total_Sales'] = df['Sales_Price_Per_Unit'] * df['Number_of_Products_Sold']
  df['Total_Cost'] = df['Cost_Per_Unit'] * df['Number_of_Products_Sold']
  df['Profit'] = df['Total_Sales'] - df['Total_Cost']
  ```

Where to look for context

- `profit_analysis.ipynb` — primary logic, visualizations, and export step
- `README.md` — user-facing run instructions
- `requirements.txt` — pinned dependency versions

If anything is unclear

- Ask whether changes should remain notebook-first or be refactored into importable modules, and whether the `profit_analysis_results.csv` export path can be changed.

When merging: if a `.github/copilot-instructions.md` already exists, merge by preserving any project-specific developer notes and appending authoritative facts above (entrypoint, column names, export path).

-- End of instructions

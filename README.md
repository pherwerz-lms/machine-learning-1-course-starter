# Machine learning 1: the course folder

These files belong to the course "Machine learning 1: Learning from data" by pherwerz. Palmline and all its customers, the flats and the lettings are invented.

| File or folder | What it is for |
| --- | --- |
| `compose.yaml` | starts the notebook: `docker compose up -d`, then `docker compose logs notebook` for the address, and `docker compose down` to stop |
| `Dockerfile`, `requirements.txt` | the recipe for the image: Python 3.13, JupyterLab, NumPy, pandas, Matplotlib and scikit-learn, all with exact versions. It is the same image as in Data analysis with Python |
| `data/` | the data of the lessons and practices. The notebook can read them, and cannot change them |
| `data/audit/`, `leaky_audit.ipynb` | the mini project "find the leaks" |
| `data/final/` | the file of the final exercise |
| `data/project/` | the two files to choose from for the project |
| `project/` | the templates for your project, and a small program that looks it over before you hand it in |
| `SHA256SUMS.txt` | the fingerprints of the data files. `sha256sum -c SHA256SUMS.txt` shows whether one was changed |

Keep your own notebooks in this folder, beside `compose.yaml`. The lesson "Setting up: the notebook and scikit-learn" explains each step.

## Where the data come from

- `data/project/bike_hire.csv`: Bike Sharing, Hadi Fanaee-T, UCI Machine Learning Repository, https://doi.org/10.24432/C5W894, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The hourly table. No value was changed.
- `data/project/adult_income.csv`: Adult, Barry Becker and Ronny Kohavi, UCI Machine Learning Repository, https://doi.org/10.24432/C5XW20, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two parts are in one file, with names for the columns. A question mark became an empty field.
- All other files are made up for the course.

## Licence

The code and the invented data in this repository are under the MIT licence: see `LICENSE`. You may copy, change and publish them, as long as the notice stays. Material that comes from others keeps its own licence, as named above.

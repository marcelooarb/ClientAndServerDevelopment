# CS 340 Client/Server Development

## Grazioso Salvare dashboard

This dashboard helps Grazioso Salvare review Austin Animal Center records for potential search-and-rescue dogs. The three rescue filters apply the client’s breed, sex, and age criteria. Staff can review the matching records in a sortable table, see which breeds appear in the results, and view the recorded location for a selected animal.

- [Final dashboard notebook](ProjectTwoDashboard.ipynb)
- [Project Two README with screenshots (Word)](Project%20Two.docx)
- [Reusable Python CRUD module](CRUD_Python_Module.py)
- [Austin Animal Center dataset](aac_shelter_outcomes.csv)

To run the notebook in JupyterLab, import the CSV into the MongoDB `aac.animals` collection and use an account with read access. The CRUD module connects to MongoDB on `localhost:27017` and prompts for the password when the notebook runs. Keep the supplied logo in the same directory as the notebook.

## Module Eight journal

### Writing maintainable, readable, and adaptable programs

I give each part of a program a clear responsibility and use names that describe what each function does. In Project One, I put the MongoDB connection and the create, read, update, and delete methods in the `AnimalShelter` class. In Project Two, the dashboard used the same `read()` method to load the full dataset and to fetch records for a selected rescue category. I could adjust the rescue criteria in the dashboard’s query function while keeping the database connection code in one place. I could also reuse the module in a reporting notebook that summarizes shelter outcomes or in a staff tool that updates animal records.

### Approaching a client’s problem

I translated Grazioso Salvare’s requirements for water rescue, mountain or wilderness rescue, and disaster or individual tracking into MongoDB queries. I tested each filter and reset in the dashboard and checked that the table, pie chart, and map showed the expected records. This project went beyond earlier assignments that focused on individual programming tasks because I had to make the database, Python module, and dashboard work together for a client’s workflow. For a future client, I would start by asking what decisions they need to make with the data, then inspect sample records, define field types and validation rules, and test common queries with missing values and records at the edges of the criteria.

### Why computer science matters

Computer scientists design and test systems that help people use information and make decisions. Grazioso Salvare staff could use the dashboard to narrow a large collection of shelter records to a shortlist for each kind of rescue work. Applying the same criteria each time would make that initial review more consistent and give staff more time to evaluate individual dogs before choosing which ones to consider for training.

### AI acknowledgment

I used OpenAI’s ChatGPT (Codex) to help draft this reflection from my Project Two notebook and README. [Shapiro Library guidance on acknowledging and citing AI](https://libguides.snhu.edu/c.php?g=157152&p=10664689)

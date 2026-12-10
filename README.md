# CS 340 Client/Server Development

## Project files

- [Final dashboard notebook](ProjectTwoDashboard.ipynb)
- [Project Two README with screenshots (Word)](Project%20Two.docx)
- [Reusable Python CRUD module](CRUD_Python_Module.py)
- [Austin Animal Center dataset](aac_shelter_outcomes.csv)

## 7-2 Project Two Submission

Name: Marcelo Barbosa

Date: December 8, 2026

### Project Two README

### About the Project

For this project, I finished developing the Grazioso Salvare dashboard using Python, MongoDB, and Dash. The purpose of the dashboard is to help identify dogs that could be good candidates for different types of search-and-rescue training.

The dashboard connects to the Austin Animal Center database and allows users to filter animal records based on the rescue type. It also displays the results in an interactive table, a pie chart, and a map.

### Tools Used

I used MongoDB to store the animal records and PyMongo to connect the database to Python. MongoDB works well for this project because the information is stored in documents, and Python can retrieve specific records using queries.

I used the CRUD Python module from Project One to connect to MongoDB and retrieve the animal records. Dash was used to build the dashboard and handle interactions between the filters, table, and charts. I also used Plotly to create the pie chart and Dash Leaflet to display the map.

I completed the work in JupyterLab using Codio.

### Dashboard Functionality

The dashboard has four filtering options: Water Rescue, Mountain or Wilderness Rescue, Disaster or Individual Tracking, and Reset.

Each rescue filter searches for dogs based on the breeds, sex, and age requirements provided by Grazioso Salvare. When a filter is selected, the data table and charts update automatically.

The table allows users to view, sort, filter, and select animal records. The pie chart shows the distribution of breeds in the selected results. The map displays the location of the selected animal.

The Reset option removes the rescue filters and brings back the complete animal dataset.

### Getting Started

To run the project, MongoDB must be running with the Austin Animal Center dataset imported into the aac database. The aacuser account must also have permission to read the animal records.

The ProjectTwoDashboard.ipynb notebook, CRUD_Python_Module.py file, and Grazioso Salvare logo must be available in the project folder.

Open the notebook in JupyterLab, configure the database credentials, and run the code. Once the Dash application starts, open the dashboard link to view the application.

### Challenges

One challenge I had was connecting the dashboard to MongoDB. At first, the connection failed because the password in the notebook did not match my database account. I corrected the credentials and tested the connection again.

Another challenge was making sure the dashboard components updated correctly when different rescue filters were selected. I tested each filter separately and checked that the table, pie chart, and map displayed the matching results.

After testing the Water Rescue, Mountain or Wilderness Rescue, Disaster or Individual Tracking, and Reset options, the dashboard worked as expected.

### Testing and Results

The following screenshots show the dashboard running with the complete dataset and each required rescue filter. They demonstrate that the table and charts respond to the user's selections.

![Project Two dashboard screenshot 1](docs/screenshots/dashboard-01.png)

![Project Two dashboard screenshot 2](docs/screenshots/dashboard-02.png)

![Project Two dashboard screenshot 3](docs/screenshots/dashboard-03.png)

![Project Two dashboard screenshot 4](docs/screenshots/dashboard-04.png)

![Project Two dashboard screenshot 5](docs/screenshots/dashboard-05.png)

![Project Two dashboard screenshot 6](docs/screenshots/dashboard-06.png)

![Project Two dashboard screenshot 7](docs/screenshots/dashboard-07.png)

![Project Two dashboard screenshot 8](docs/screenshots/dashboard-08.png)

![Project Two dashboard screenshot 9](docs/screenshots/dashboard-09.png)

![Project Two dashboard screenshot 10](docs/screenshots/dashboard-10.png)

![Project Two dashboard screenshot 11](docs/screenshots/dashboard-11.png)

![Project Two dashboard screenshot 12](docs/screenshots/dashboard-12.png)

### Resources

- [MongoDB Documentation](https://www.mongodb.com/docs/)
- [PyMongo Documentation](https://pymongo.readthedocs.io/)
- [Dash Documentation](https://dash.plotly.com/)
- [Plotly Python Documentation](https://plotly.com/python/)
- [Austin Animal Center Outcomes Dataset](https://doi.org/10.26000/025.000001)

## Module Eight journal

### Writing maintainable, readable, and adaptable programs

I give each part of a program a clear responsibility and use names that describe what each function does. In Project One, I put the MongoDB connection and the create, read, update, and delete methods in the `AnimalShelter` class. In Project Two, the dashboard used the same `read()` method to load the full dataset and to fetch records for a selected rescue category. I could adjust the rescue criteria in the dashboard’s query function while keeping the database connection code in one place. I could also reuse the module in a reporting notebook that summarizes shelter outcomes or in a staff tool that updates animal records.

### Approaching a client’s problem

I translated Grazioso Salvare’s requirements for water rescue, mountain or wilderness rescue, and disaster or individual tracking into MongoDB queries. I tested each filter and reset in the dashboard and checked that the table, pie chart, and map showed the expected records. This project went beyond earlier assignments that focused on individual programming tasks because I had to make the database, Python module, and dashboard work together for a client’s workflow. For a future client, I would start by asking what decisions they need to make with the data, then inspect sample records, define field types and validation rules, and test common queries with missing values and records at the edges of the criteria.

### Why computer science matters

Computer scientists design and test systems that help people use information and make decisions. Grazioso Salvare staff could use the dashboard to narrow a large collection of shelter records to a shortlist for each kind of rescue work. Applying the same criteria each time would make that initial review more consistent and give staff more time to evaluate individual dogs before choosing which ones to consider for training.

### AI acknowledgment

I used OpenAI’s ChatGPT (Codex) to help draft this reflection from my Project Two notebook and README. [Shapiro Library guidance on acknowledging and citing AI](https://libguides.snhu.edu/c.php?g=157152&p=10664689)

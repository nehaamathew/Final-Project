# Analyzing Trends in Vocal Synthesizer Use
## Libraries needed to run python modules
The following python libraries are required in order to run the code:
- pandas
- plotly.express

## How to Obtain Data
In order to get the data needed for the analysis, `data_collection.py` is needed to generate a `csv` file with the relevant data from [VocaDB](https://vocadb.net/api/)  
In `data_collection.py`, change line 10's boolean value to be True before running the file to start collecting data:
```
START_COLLECTION = True
```

## Python Files to Run
There are 3 main python files used to produce the results and visualizations, each correpsonding to a research question.  

`song_length.py` produces the results for Research Question 1:  
> How much has song length changed over time?

`genre.py` produces the results for Research Question 2:  
> How has the share of different genres changed over time and does this differ for popular songs?

`vocal_synth.py` produces the results for Research Question 3:  
> How has the representation of certain vocal synthesizers changed over time?

Each of these files save the visualizations as a `png`, but it will also pop up on a default browser for the user to be able to interact with it.
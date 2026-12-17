# pokemon_power_creep
Nathanael: 11-10-26 (2 hrs)
-set up repository on personal computer
-did initial run of figuring out how to use api to get initial results

Nathanael: 11-12-26 (3 hrs)
-created file for creating the features and labels into the file
-made a method for getting the label for an example
-created a method for finding the feature that was hypothesized to be the most important for a given example. 

Nathanael: 11-13-26 (4hrs)
-created methods for getting features
-tested to make sure these method works
-set up the ability to create the data sets.
-created a method for finding the feature that was hypothesized to be the most important for a given example. -

Xander & Nathanael: 11-18-26 (1 hr)
-Planning structure of data collection
-Making code more readable for human eyes without becoming tedious for the screen reader
-Getting on the github repository
-Check edge cases on pokemon generation identification

Xander: 11-22-26 (2 hrs)
-Going through api pokemon storage to understand structure
-Creating list of keywords to drop when creating dataset
-Build make_form_list function

Nathanael: 11-26-2026 (2 hrs)
-went through api  to figure out how Ids work for altenrate forms
-updated the stat means to account for altenrate forms
-began making the function to create the files of the data sets. 

Xander: 11-27-26 (2 hrs)
-Refactor pokemon builder to minimize API calls
-Restructure code to be object oriented
-Implement basic pokemon object

Nathanael: 11-28-2026 (3hrs)
-edited the methods in the pokemon files to use the pokemon object representation
-made sure the stats mean worked and added a method to find the difference between the stats and the mean for the stats.
-created the str method in the pokemon class
-created and worked on the method to write to the train and test files. 

Xander: 11-29-2026 (2 hrs)
- Reduce redundant api falls
- Refactor Pokemon class to be more similar to Example class

Nathanael: 11-30-2026 (4 hrs)
-edited the pokemon file to handle different forms so that the label is made correctly
-edited the types method in the pokemon_files to reduce the number of api calls
-debugged the read files methods tand made sure the data is being put into the files correctly.
-began working on taking in the text files and making a partition object out of them, along with converting continious features into discreet features.

Nathanael: 12-1-2026 (5hrs)
-finished coding the read files method
-debugged the read files file so that it works correctly
-started working on the runa anlsyis file for doing the analysis of the data. 

Nathanael: 12-2-2026 (5 hrs)
-edited the run analysis file so that it works with different lablesbesides zero and one.
-added a read test file method so that the switch points from the training data are preserved in the test data
-debugged the run analysis method
-began finding results of which ends up being the best feature. 

Nathanael: 12-3-2026(3 hrs)
-changed the way the abilities were calculated to find the number ofa biltiies instead of the string of the ability
-added features of the number of abilites, hiegh,weight, and number of moves learned.
-tested to make sure the new things worked and running the analysis can be done. 

Xander: 12/8/26 (4 hrs)
- Work on presentation
- Optimize run_analysis and read_files
- Work on information gain

Nathanael: 12-13-2026 (1hr)
-began making function to find all combinations of a nested list 
-started doing testing to try and fix it and make it actually work as intended. 

Nathanael: 12-15-2026 (6 hrs)
-redid the combinations method to make it work better and ensured it did so. 
-moved the combinations method from the read_files file to the run_analysis file. 
-created a pokemon_nb file for the naive base model.
-created a class for naive base using the implemtnation done in class.
-shifted it to make sure it was taking in the way we were doing numeric features
-started on the run_nb method in the run_analysis file to run analysis based on the model in terms of accuracy of predictions.

Nathanael: 12-16-2026 (3 hrs)
-finished up the run nb method 
-started debugging the run nb method.
-made the rune tnropy nb method
-deugging the pokemon nb class.

Xander: 12/16/26 (4 hrs)
- Finish naive bayes algorithm
- Data visualization of naive bayes
- upload photos and slideshow to repository
- add references and ai reflection

References:
- Data sourced from pokeapi.co
- Presentation references https://www.doria.fi/bitstream/handle/10024/186340/mannstrom_david.pdf

I (Xander only) used Antigravity for parts of this project. Both of us have issues with AI so did not want to use it exclusively, but I wanted to get practice using it as a tool. It was extremely useful for locating errors and writing code, but I decided to read through everything it outputted and make sure I understood the results before incorporating them. It greatly accelerated my progress rate, and most suggestions were helpful. The most unhelpful thing it did was it would often combine several things into inline for loops/if statments/other things that were too condensed for me to understand what was happening.

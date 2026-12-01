"""
Author(s): Nathanael Ogden
Date: 11/30/2026
this takes in the names of the training and test data sets and turns them into parititon and example objects
"""
import collections
class Example:

    def __init__(self, features, label):
        """Helper class (like a struct) that stores info about each example."""
        # dictionary. key=feature name: value=feature value for this example
        self.features = features
        self.label = label # in {-1, 1}

class Partition:

    def __init__(self, data, F):
        """Store information about a dataset"""
        # list of Examples
        self.data = data
        self.n = len(self.data)

        # dictionary. key=feature name: value=list of possible values
        self.F = F
#helper functions
def read_file(file_name):
    """
    this function makes a data text file into a partition object instance
    file_name: a string representing the name of the data file
    return a parition object of the data in the file.
    """
    data_file=open(file_name,"r")
    #create a ered dictionary of the feature names with an empty list for each one. 
    features=collections.OrderedDict()
    #read the first line which is equal to header and split it to turn it into a list
    header=data_file.readline()[:-1].split(",")
    for i in range(len(header)):
        features[header[i]]=[]
    #create a nested list for the data
    data=[]
    labels=[]
    #for the rest of the lines, use a for loop to split up the string and add the data to the data matrix and the label to the labels list.. 
    for line in data_file:
        line=line.split(",")
        
        data.append(line[1:38])
        labels.append(line[-1])
    digits=["-","0","1","2","3","4","5","6","7","8","9"]
    #for the first line in data, check to see if any value starts with a digit, and is therefore continous, and if so, convert it to be a discreet feature.
    for j in range(len(data[0])):
        if data[0][j] in digits:
            features,data=convert_feature(features,data,labels,j)
    
def convert_feature(features,data,labels,Ffeature_index):
    """
    this converts a  continuous feature into a discreet features
    features: a dicitonary of feature names and values
    data: a nested list of the data in the file
    labels: a list for the label of each example.
    feature_index: an int representing the index of the feature that needs to be converted.
    returns a list including the new features dict and data matrix. 
    """
    #create a nested list, holding the value for the feature for each example and the value of the label. 
    feature_label_list=[]
    
    for i in range(len(data)):
        feature_label_list.append([data[i][Ffeature_index],labels[i]])
    #sort the examples based off the feature. 
    feature_label_list.sort(key=lambda elem:elem[0])
    #merge the examples that have the same feature values together. 
    current_example=feature_label_list[0]
    i=1
    #use a while loop to go through the examples, moving on the pointer i if the two near values do not have the same value for the features and otherwise, deleting the enxt example and either keeping or updating the label of the current example. 
    while i<len(feature_label_list):
        if current_example[0]==feature_label_list[i][0]:
            if current_example[1]==feature_label_list[i][1]:
                del feature_label_list[i]
            else:
                current_example[1]="none"
                del feature_label_list[i]
        else: 
            current_example=feature_label_list[i]
            i=i+1
    #tthen, go through the new feature label list to find the switch points for the discreet features.
    switch_points=[]
    for j in range(len(feature_label_list)-1):
        if feature_label_list[i][1]!=feature_label_list[i+1][1]:
            switch_points.append((feature_label_list[i][0]+feature_label_list[i+1][0])/2)
    #add the switchpoints to the features dictionary.
    feature_name=list(features)[Ffeature_index]
    for k in range(len(switch_points)):
        new_feature_name=feature_name+"<="+switch_points[k]
        features[new_feature_name]=[]
    #then, for each example, add the new feature values to the end of the example and delete the pre existing feature value using a for loop
    for m in range(len(data)):
        for n in switch_points:
            if data[m][Ffeature_index]<=switch_points[n]:
                data[m].append("yes")
                
            else:
                data[m].append("no")
        del data[m][Ffeature_index]
    #return the new features and data
    return [features,data]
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
        if data[0][j][0] in digits:
            return
    return
def convert_feature(features,data,labels,Ffeature_index):
    """
    this converts a  continuous feature into a discreet features
    features: a dicitonary of feature names and values
    data: a nested list of the data in the file
    labels: a list for the label of each example.
    feature_index: an int representing which feature needs to be converted. 
    returns a list including the new features dict and data matrix. 
    """
    #create a nested list, holding the value for the feature for each example and the value of the label. 
    feature_label_list=[]
    for i in range(len(data)):
        feature_label_list.append([data[i][Ffeature_index],labels[i]])
    
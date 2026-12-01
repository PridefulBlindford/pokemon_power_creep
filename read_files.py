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

#main
def main():
    train_partition=read_file("pokemon_train.txt")
    test_partition=read_file("pokemon_test.txt")
    print(train_partition.data[0].features)
    print(test_partition.data[0].features)
#helper functions
def read_file(file_name):
    """
    this function makes a data text file into a partition object instance
    file_name: a string representing the name of the data file
    . 
    return a parition object of the data in the file.
    """
    data_file=open(file_name,"r")
    #create a ered dictionary of the feature names with an empty list for each one. 
    
    #read the first line which is equal to header and split it to turn it into a list of intial features
    features=data_file.readline()[:-1].split(",")[1:-1]
    
    #create a nested list for the data
    data=[]
    labels=[]
    #for the rest of the lines, use a for loop to split up the string and add the data to the data matrix and the label to the labels list.. 
    for line in data_file:
        line=line.split(",")
        
        data.append(line[1:-1])
        labels.append(line[-1][0])
    digits=["-","0","1","2","3","4","5","6","7","8","9"]
    #for the first line in data, check to see if any value starts with a digit, and is therefore continous, and if so, convert it to be a discreet feature.
    features_converted=[]
    for j in range(len(data[0])):
        if data[0][j][0] in digits:
            new_features_data_list=convert_feature(features,data,labels,j)
            features=new_features_data_list[0]
            data=new_features_data_list[1]
            
            features_converted.append(features[j])
            
    #based on the list of features, use this to create a dictionary skipping the features that have been converted. 
    f=collections.OrderedDict()
    for feature in features:
        if feature in features_converted:
            
            continue
        f[feature]=[]
    #create a list of examples 
    examples=[]
    #use a for loop to add the example to the example lists, and add the values to the features dictionary if the value is not already in the feature dicitonary
    for k in range(len(data)):
        #create a dictionary for the current example, and add each value to the feature name corresponding with the column, and add that value to the features dicitonary if it is not already there, and skip it if it has been converted into a discreet feature..
        current_example=collections.OrderedDict()
        for m in range(len(data[k])):
            if features[m] in features_converted:
                continue
            if data[k][m] not in f[features[m]]:
                f[features[m]].append(data[k][m])
            current_example[features[m]]=data[k][m]
        examples.append(Example(current_example,labels[k]))
#return a partition object
    return Partition(examples,f)    


def convert_feature(features,data,labels,feature_index):
    """
    this converts a  continuous feature into a discreet features
    features: a list containg the current feature names
    data: a nested list of the data in the file
    labels: a list for the label of each example.
    feature_index: an int representing the index of the feature that needs to be converted.
    returns a list including the new features dict and data matrix. 
    """
    #create a nested list, holding the value for the feature for each example and the value of the label. 
    feature_label_list=[]
    
    for example in data:
        feature_label_list.append([float(example[feature_index]),labels[data.index(example)]])
    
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
        if feature_label_list[j][1]!=feature_label_list[j+1][1]:
            switch_points.append((feature_label_list[j][0]+feature_label_list[j+1][0])/2)
    
    #add the switchpoints to the features dictionary.
    feature_name=features[feature_index]
    for switch_point in switch_points:
        new_feature_name=feature_name+"<="+str(switch_point)
        features.append(new_feature_name)
    
    #then, for each example, add the new feature values to the end of the example 
    
    
    for m in range(len(data)):
        for n in range(len(switch_points)):
            if float(data[m][feature_index])<=switch_points[n]:
                
                data[m].append("yes")
                
            else:
                data[m].append("no")
        
        
        
        
    
    #return the new features and data
    return [features,data]

if __name__ == "__main__":
    main()

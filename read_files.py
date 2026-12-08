"""
Author(s): Nathanael Ogden
Date: 11/30/2026
this takes in the names of the training and test data sets and turns them into parititon and example objects
"""
import collections
#classes
class Example:

    def __init__(self, features, label):
        """Helper class (like a struct) that stores info about each example."""
        # dictionary. key=feature name: value=feature value for this example
        self.features = features
        self.label = label

class Partition:

    def __init__(self, data, F):
        """Store information about a dataset"""
        # list of Examples
        self.data = data
        self.n = len(self.data)

        # dictionary. key=feature name: value=list of possible values
        self.F = F


    def find_entropy(self,example_list):
        """
        this finds the entropy of a list of examples
        self: the variables created in the constructor of the partition class
        example_list: the list of examples that is being used to find entropy
        return the value of the entropy. 
        """
#create a dictionary of the counts of each label class in the example list using the find class counts method. 
        class_counts=self.find_class_counts(example_list)        
        #create a list for the probability of each label class in the list of examples. 
        class_probs_list=[]
        #use a for loop to go through each key in the class counts dictioniary. 
        for key in class_counts:
            #for each key in the dictionary, add the class label  to the class prob list by dividing the class counts by the length of the list of examples. probability 
            class_probs_list.append((class_counts[key]/len(example_list)))
        #create a variable for the total entropy value to be returned. 
        entropy=0
        #use a for loop to go through each of the class prob values, and add the probability value times negative one times the log 2 of the value to the total entropy value. 
        for i in range(len(class_probs_list)):
            entropy=entropy+class_probs_list[i]*-1*math.log2(class_probs_list[i])
        return entropy

    def find_class_counts(self,example_list):
        """
        find the counts of each label class in the example list. 
        self: the variables created in the partition class construcotr. 
        example_list: a list of all of the examples. 
        returns a dictionary where each key is a label class and each value is the number of examples that have that label class. 
        """
        #create a dictionary of class counts to be returned. 
        class_counts={}
        #for each example, if the label of theexample is not already a key in the dicitonary add it and then add one to the key of the label value for every example. 
        for i in range(len(example_list)):
            if not example_list[i].label in list(class_counts):
                class_counts[example_list[i].label]=0
            class_counts[example_list[i].label]=class_counts[example_list[i].label]+1
        return class_counts

    def best_feature(self):
        """
        this finds the best feature using information gain
        self: the variables created in the partition class's constructor
        returns a string of the best feature. 
        """
        #create a list of the values of information gain for each feature in the data, along with the entropy of all of the data. 
        info_gain_values=[]
        main_entropy=self.find_entropy(self.data)
        
        print("Info Gain:")
        #use a for loop to go through each feature in the data. 
        for key in self.F:
            #create a dictionary of the  lists of example that each value for the given feature. 
            feature_value_dict=self.create_feature_value_dict(key)
            #create a value for the condtional entropy of the feature. 
            conditional_entropy=0
            #use a for loop to go through each value of the feature using the feature value dictionary created. 
            for value_key in feature_value_dict:
                #add the value of the condtional entropy by dividing the length of the example list and dividng by the numberof examples and multiplying that by the entropy of the examples that have the feature value. 
                conditional_entropy=conditional_entropy+(len(feature_value_dict[value_key])/self.n)*self.find_entropy(feature_value_dict[value_key])
            #subtract the condtional entropy value found from the main entropy value to find the information gained for this feature and print it out before adding it to the info gained values list. 
            info_gained_value=main_entropy-conditional_entropy
            print(key+", "+str(info_gained_value))
            info_gain_values.append(info_gained_value)
        #find the max in the values list and return the feature it is connected to as the best feature. 
        return list(self.F)[info_gain_values.index(max(info_gain_values))]

    def create_feature_value_dict(self,feature_name):
        """
        this creates the list of examples for each value for the given feature
        self: variables that were created in the parititon's class constructor. 
        feature_name: a string representing the name of the feature to be used
        retruns a dcitonary that holds a list of examples for each value for the given feature. 
        """
        #create a feature value dictionary to be returned. 
        feature_value_dict={}
        feature_value_dict={}
        #use a for loop to go through each value of the feature and add it as a key in the dictionary. 
        for i in range(len(self.F[feature_name])):
            feature_value_dict[self.F[feature_name][i]]=[]
        #for each example in the data, find the value of the given feature andd add it to the list for the key of the given feature value. 
        for i in range(len(self.data)):
            feature_value_dict[self.data[i].features[feature_name]].append(self.data[i])
        return feature_value_dict

    def best_feature_classification (self):
        """
        this finds the best feature using classification accuracy 
        self: the variables created in the partition class. 
        returns a string of the best feature. 
        """
#create a list of the classification accuracy values for each feature. 
        classification_accuracy_values=[]
        print("Classification Accuracy:")
        #use a for loop to go through each feature of the data. 
        for key in self.F:
            #use the create feature value dictionary method to create the dictionary. 
            feature_value_dict=self.create_feature_value_dict(key)
            #create a vairable for the amount of examples that are in the mjaority class. 
            num_majority_class=0
            #go through the values of the given features using  a for loop
            for value_key in feature_value_dict:
                #create the counts of the classes for the feature value. 
                class_counts=self.find_class_counts(feature_value_dict[value_key])
                #if there is no values in the class counts, continue the for loop. 
                if len(class_counts)==0:
                    continue
                #find the max of the values of the class counts and add it to the total of the majority classes for the feautre. 
                majority_class=max(list(class_counts.values()))
                num_majority_class=num_majority_class+majority_class
            #divide the number of the majority class by the total number of examples and add  that to the class accuracy values 
            class_accuracy_value=num_majority_class/self.n
            print(key+", "+str(class_accuracy_value))
            classification_accuracy_values.append(class_accuracy_value)
        #find the feature  that corresponds the the maximum value. 
        return list(self.F)[classification_accuracy_values.index(max(classification_accuracy_values))]
#main
def main():
    train_partition=read_train_file("pokemon_train.txt")
    test_partition=read_test_file("pokemon_test.txt",train_partition)
    print(train_partition.data[0].features)
    print(test_partition.data[0].features)
#helper functions
def read_train_file(file_name):
    """
    this function makes a training data text file into a partition object instance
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

def read_test_file(file_name,train_partition):
    """
    this method reads in a test data file and reads it into a partition object.
    file_name: a string representing the name of the file
    train_partition: a instance of the partition object for the training data
    return a instance of the partition object for the test data.
    """
    training_feature_names=list(train_partition.F)
    test_file=open(file_name,"r")
    #create a list for the header of the test data
    header=test_file.readline()[:-1].split(",")[1:-1]
    #create a nested list of data through reading in the rest of the lines in the file.
    data=[]
    labels=[]
    for line in test_file:
        current_line=line.split(",")
        data.append(current_line[1:-1])
        labels.append(current_line[-1][0])

    #create of examples for the partition object
    examples=[]
    #use a for loop to go through each example in the data set, and add the data value if already discreet and otherwise add the value of yes or no based on the switch point to a dicitonary.
    for example in data:
        current_example=collections.OrderedDict()
        for training_feature in training_feature_names:
            if "<" in training_feature:
                feature_name=training_feature[:training_feature.index("<")]
                switchpoint_value=float(training_feature[(training_feature.index("<")+2):])
                if float(example[header.index(feature_name)])<=switchpoint_value:
                    current_example[training_feature]="yes"
                else:
                    current_example[training_feature]="no"
            else:
                current_example[training_feature]=example[header.index(training_feature)]
        examples.append(Example(current_example,labels[data.index(example)]))
    return Partition(examples,train_partition.F)
if __name__ == "__main__":
    main()

"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 11/30/2026
this takes in the names of the training and test data sets and turns them into parititon and example objects
"""
import collections
import math

#classes
class Example:
    def __init__(self, features, label):
        """Helper class (like a struct) that stores info about each example."""
        # dictionary. key=feature name: value=feature value for this example
        self.features = features
        self.label = label

class Partition:
    def __init__(self, data, F, numeric_features):
        """Store information about a dataset"""
        # list of Examples
        self.data = data
        self.n = len(self.data)
        self.numeric_features = set(numeric_features)

        # dictionary. key=feature name: value=list of possible values
        self.F = F

    def _conditional_entropy(self, groups):
        """
        this finds the weighted entropy of groups made by a feature split.
        groups: iterable of lists of Examples
        returns conditional entropy of the split.
        """
        cond_entropy = 0
        # loop through each list and add it to entropy
        for example_list in groups:
            if example_list:
                cond_entropy += (len(example_list) / self.n) * find_entropy(example_list)
        
        return cond_entropy

    def _categorical_information_gain(self, feature_name, entropy):
        """
        this finds information gain for one categorical feature.
        feature_name: the name of the feature being evaluated
        entropy: entropy of all examples in the partition
        returns the information gain and None (categorical features have no threshold)
        """
        #create groups containing all examples with each possible feature value.
        feature_value_dict = self.create_feature_value_dict(feature_name)
        conditional_entropy = self._conditional_entropy(feature_value_dict.values())
        return entropy - conditional_entropy, None
    
    def _numeric_information_gain(self, feature_name, entropy):
        """
        this finds the best binary information-gain split for one numeric feature.
        feature_name: the name of the continuous feature being evaluated
        entropy: entropy of all examples in the partition
        returns the best information gain and threshold that produced it.
        """
        #create a sorted list of the distinct values for the feature.
        distinct_values = sorted({example.features[feature_name] for example in self.data})
        if len(distinct_values) < 2:
            return 0.0, None

        best_gain = -1.0
        best_threshold = None

        # loop through all possible thresholds, with each as the midpoint of two sorted values
        for i in range(len(distinct_values)-1):
            left = distinct_values[i]
            right = distinct_values[i+1]
            threshold = (left + right) / 2
            less_equal = []
            greater = []

            #group examples based on threshold
            for example in self.data:
                if example.features[feature_name] <= threshold:
                    less_equal.append(example)
                else:
                    greater.append(example)

            conditional_entropy = self._conditional_entropy((less_equal, greater))
            gain = entropy - conditional_entropy
            if gain > best_gain:
                best_gain = gain
                best_threshold = threshold

        return best_gain, best_threshold
    
    def _information_gain(self):
        """
        this finds information gain for every original feature in the partition.
        returns a list of tuples in the form (feature name, information gain, threshold),
        ordered from greatest to least information gain.
        """
        if self.n == 0 or not self.F:
            return []

        #find the total entropy
        main_entropy = find_entropy(self.data)
        info_gain_scores = []

        #numeric and categorical features use different methods
        for feature_name in self.F:
            if feature_name in self.numeric_features:
                information_gain, threshold = self._numeric_information_gain(feature_name, main_entropy)
            else:
                information_gain, threshold = self._categorical_information_gain(feature_name, main_entropy)
            info_gain_scores.append((feature_name, information_gain, threshold))

        #return the highest-gain original feature first. idk how this works but it does
        return sorted(info_gain_scores, key=lambda score: score[1], reverse=True)
    
    def best_feature(self):
        """
        this finds the best feature using information gain
        self: the variables created in the partition class's constructor
        returns a string of the best feature. 
        """
        info_gain_scores = self._information_gain()

        print("Information gain for all generations:")
        #print each original feature once, along with its best numeric split if needed.
        for feature_name, information_gain, threshold in info_gain_scores:
            if threshold is None:
                print(feature_name + ": " + str(round(information_gain, 4)))
            else:
                print(feature_name + ": " + str(round(information_gain, 4)) + " (best split: <= " + str(threshold) + ")")
        
        return info_gain_scores[0][0]

    
    def create_feature_value_dict(self,feature_name):
        """
        this creates the list of examples for each value for the given feature
        self: variables that were created in the parititon's class constructor. 
        feature_name: a string representing the name of the feature to be used
        retruns a dcitonary that holds a list of examples for each value for the given feature. 
        """
        #create a feature value dictionary to be returned. 
        feature_value_dict={}
        for feat in self.F[feature_name]:
            feature_value_dict[feat]=[]
        
        #for each example in the data, find the value of the given feature and add it to the list for the key of the given feature value. 
        for example in self.data:
            val = example.features[feature_name]
            if val not in feature_value_dict:
                feature_value_dict[val]=[]
            feature_value_dict[val].append(example)
        return feature_value_dict

    def best_feature_classification(self):
        """
        this finds the best feature using classification accuracy 
        self: the variables created in the partition class. 
        returns a string of the best feature. 
        """
        if self.n == 0 or not self.F:
            return None
        
        #create a list of the classification accuracy values for each feature. 
        best_name = ""
        best_acc = -1
        main_entropy = find_entropy(self.data)

        print("Classification Accuracy:")
        #use a for loop to go through each feature of the data. 
        for feature in self.F:
            feature_groups = ""
            # different things if numeric or categorical
            if feature in self.numeric_features:
                unused, threshold = self._numeric_information_gain(feature, main_entropy)
                feature_groups = ([], [])
                for example in self.data:
                    if threshold is None or example.features[feature] <= threshold:
                        feature_groups[0].append(example)
                    else:
                        feature_groups[1].append(example)
            else:
                feature_groups = self.create_feature_value_dict(feature).values()

            num_majority_class=0
            #go through the values of the given features using a for loop
            for example_list in feature_groups:
                if example_list:
                    class_counts = find_class_counts(example_list)
                    num_majority_class += max(class_counts.values())
            
            #divide the number of the majority class by the total number of examples and add  that to the class accuracy values 
            class_accuracy=num_majority_class/self.n
            print(feature+", "+str(class_accuracy))

            # check if it's above the current best
            if class_accuracy > best_acc:
                best_acc = class_accuracy
                best_name = feature

        return best_name



#helper functions
def find_entropy(example_list):
    """
    this finds the entropy of a list of examples
    example_list: the list of examples that is being used to find entropy
    return the value of the entropy. 
    """
    if len(example_list) == 0:
        return 0
    
    #create a dictionary of the counts of each label class in the example list using the find class counts method. 
    class_counts=find_class_counts(example_list) 
    entropy=0
    
    #use a for loop to update entropy for each class
    for key in class_counts.values():
        probability = key / len(example_list)
        entropy -= probability*math.log2(probability)
    
    return entropy

def find_class_counts(example_list):
    """
    find the counts of each label class in the example list. 
    self: the variables created in the partition class construcotr. 
    example_list: a list of all of the examples. 
    returns a dictionary where each key is a label class and each value is the number of examples that have that label class. 
        """
    #create a dictionary of class counts to be returned. 
    class_counts={}
    #for each example, if the label of the example is not already a key in the dicitonary add it and then add one to the key of the label value for every example. 
    for example in example_list:
        class_counts[example.label]=class_counts.get(example.label, 0)+1
    
    return class_counts

def _is_numeric_column(data, col):
    """
    data: the data
    col: the column
    returns True if every value in column col can be a float.
    """

    # start as false in case there are no values
    saw_value = False
    for row in data:
        saw_value = True
        try:
            float(row[col])
        except ValueError:
            return False
    return saw_value    

def convert_feature(features,data,labels,feature_index):
    """
    this converts a continuous feature into discrete feature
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
    
    #then go through the new feature label list to find the switch points for the discreet features.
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

def read_train_file(file_name):
    """
    this function makes a training data text file into a partition object instance
    file_name: a string representing the name of the data file
    return a parition object of the data in the file.
    """
    data_file=open(file_name,"r")
    
    #read the first line which is equal to header and split it to turn it into a list of intial features
    header=data_file.readline().strip().split(",")
    source_features = header[1:-1]
    data=[]
    labels=[]

    #for the rest of the lines, use a for loop to split up the string and add the data to the data matrix and the label to the labels list.
    for line in data_file:
        current_line=line.split(",")
        data.append(current_line[1:-1])
        labels.append(current_line[-1].strip())
    data_file.close()

    retained_indexes = []
    features = []
    # add in all features
    for index in range(len(source_features)):
        feature_name = source_features[index]
        retained_indexes.append(index)
        features.append(feature_name)

    #find which features are numeric
    numeric_features = set()
    for feature_index in range(len(features)):
        index = retained_indexes[feature_index]
        feature_name = features[feature_index]
        if _is_numeric_column(data, index):
            numeric_features.add(feature_name)

    #based on the list of features, use this to create a dictionary skipping the features that have been converted. 
    feature_values=collections.OrderedDict()
    for feature in features:
        feature_values[feature]=[]
    
    examples=[]

    #turn each row into an Example, converting numeric values to floats.
    for row_index in range(len(data)):
        row = data[row_index]
        #create a dictionary for the current example, and add each value to the feature name corresponding with the column, and add that value to the features dicitonary if it is not already there, and skip it if it has been converted into a discreet feature.
        current_example = collections.OrderedDict()
        for feature_index in range(len(features)):
            index = retained_indexes[feature_index]
            feature_name = features[feature_index]

            value = row[index]
            if feature_name in numeric_features:
                value = float(value)
            
            current_example[feature_name] = value
            if value not in feature_values[feature_name]:
                feature_values[feature_name].append(value)
        examples.append(Example(current_example, labels[row_index]))

    return Partition(examples,feature_values,numeric_features)

def read_test_file(file_name,train_partition):
    """
    this method reads in a test data file and reads it into a partition object.
    file_name: a string representing the name of the file
    train_partition: a instance of the partition object for the training data
    return a instance of the partition object for the test data.
    """
    test_file=open(file_name,"r")
    #create a list for the header of the test data
    header=test_file.readline().strip().split(",")
    source_features = header[1:-1]
    data=[]
    labels=[]

    for line in test_file:
        current_line=line.split(",")
        data.append(current_line[1:-1])
        labels.append(current_line[-1].strip())
    test_file.close()

    training_feature_names = list(train_partition.F)

    examples=[]
    #turn each row into an Example, converting numeric values to floats.
    for index in range(len(data)):
        row = data[index]
        current_example = collections.OrderedDict()
        for feature_index in range(len(training_feature_names)):
            feature_name = training_feature_names[feature_index]
            value = row[feature_index]
            # convert to float if possible
            if feature_name in train_partition.numeric_features:
                value = float(value)
            current_example[feature_name] = value
        examples.append(Example(current_example, labels[index]))
    
    return Partition(examples,train_partition.F,train_partition.numeric_features)

def find_combinations (combo_list):
    """
    this finds the combinations of a nested list based off the indicies of each sub list.
    combo_list: a nsested list representing the different things that the combiantions need to be found.
    returns a nested list of combinations where each sub list is a list of integers where each index is the index for the sub list of the given list.
    """
    #create a list for the final list to be returned, along with a list that represents the indicies of the current combination.
    final_list=[]
    all_combos=[]
    
    #add zero to the all_combos list for each sub list in the nested list given. 
    for combo in combo_list:
        all_combos.append(0)
    #add the all zeroes version of the all combos list to the final list to be returned.
    final_list.append(all_combos)
    
    #use a while loop to go through all the combinations, or until we have reached the end of the final list.
    while all_combos[-1]<len(combo_list[-1]):
        #add one for the first slot, and then check to see if the first slot has overfilled.
        all_combos[0]+=1
        
        if all_combos[0]>=len(combo_list[0]):
            #if the first slot is overfilled, create a current slot variable and then reset the current slot to zero and add one to the enxt slot and do so until either there is no overfilling or the last slot is reached. 
            current_slot=0
            while all_combos[current_slot]>=len(combo_list[current_slot]):
                #if the current slot is at the maximum and the last slot has been reached, break out of the loop and otherwise set the current slot to one, add one to the current slot variable, and add one to the new current slot. 
                if current_slot==len(combo_list)-1 and all_combos[current_slot]>=len(combo_list[current_slot]):
                    break
                all_combos[current_slot]=0
                
                current_slot+=1
                all_combos[current_slot]+=1
            
        
        final_list.append(all_combos)
    return final_list



print(find_combinations([[0,1],[0,1],[0,1]]))
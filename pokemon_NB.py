"""
Name: Nathanael Ogden
Date: 12/15/2026
this holds the class for naive bayse class and finding the accuracy of naive base.
"""
import math
import read_files
class PokemonNB:
    def __init__(self,partition,thresholds):
        """
        this creates an instance of the PokemonNB class, which runs naive base for the pokemon data.
        partition: a partition of the training data
        thresholds: a list of floats representing the values for each numeric feature that should be split upon based on the value for each numeric feature for the pokemon.
        creates an instance of the PokemonNB class. 
        """
        self.partition=partition
        self.thresholds=thresholds
        
        #use class counts to  find the number in each label class.
        self.class_counts=read_files.find_class_counts(self.partition.data)
        #then, make a nested dictionary whfor the feature value counts where the first level is each key in the class counts dictionary. 
        self.feature_value_counts={}
        for key in self.class_counts:
            self.feature_value_counts[key]={}
            #then, insert dictionaries for each feature found in the partition. 
            for feature_key in self.partition.F:
                threshold_index=0
                self.feature_value_counts[key][feature_key]={}
                #if the feature is not numeric, insert the values found in the dictionary in the aprtiiton and if it is numeric, then insert either less than the treshold or greater than the trehsold. 
                if feature_key not in self.partition.numeric_features:
                    for feature_value in self.partition.F[feature_key]:
                        self.feature_value_counts[key][feature_key][feature_value]=0
                else:
                    current_threshold=self.thresholds[threshold_index]
                    threshold_index+=1
                    self.feature_value_counts[key][feature_key]["<= "+str(current_threshold)]=0
                    self.feature_value_counts[key][feature_key]["> "+str(current_threshold)]=0
        
        #go through all examples, and using a for loop and put them into the dicitonary according to their label, and add one for each feature and feature value that the xample has.
        for example in self.partition.data: 
            for f_key in self.partition.F:
                threshold_index=0
                #if the feature is not a numeric feature, add one to the value in the feature value counts dictionary that pertains to the current feature value. 
                if f_key not in self.partition.numeric_features:
                    self.feature_value_counts[example.label][f_key][example.features[f_key]]+=1
                #if the feature is numeric, find the trehsold for the feature and check to see if the current feature value is either less than or equal to the threshold or greater than the thereshold and add it to the corresponding feature value in the dictionary.
                else:

                    current_threshold=self.thresholds[threshold_index]
                    threshold_index+=1
                    if example.features[f_key]<=current_threshold:
                        self.feature_value_counts[example.label][f_key]["<= "+str(current_threshold)]+=1
                    else:
                        self.feature_value_counts[example.label][f_key]["> "+str(current_threshold)]+=1
        self.feature_value_probs=dict.copy(self.feature_value_counts)
        #for each feature value in the feature value counts dicitonary, turn the count into the theta value.
        for c_key in self.class_counts:
            for feature_kkey in self.partition.F:
                for feature_value_key in self.feature_value_counts[key][feature_key]:
                    
                    if feature_key not in self.partition.numeric_features:
                        self.feature_value_probs[c_key][feature_key][feature_value_key]=math.log((self.feature_value_counts[c_key][feature_key][feature_value_key]+1)/(self.class_counts[c_key]+self.partition.F[feature_key]))
                    else:
                        
                        self.feature_value_probs[c_key][feature_key][feature_value_key]=math.log((self.feature_value_counts[c_key][feature_key][feature_value_key]+1)/(self.class_counts[c_key]+2))
        #then, turn the values in the class counts dicitonaries into the likleyhood values using a for loop
        for c_key_two in self.class_counts:
            self.class_counts[c_key_two]=math.log((self.class_counts[c_key_two]+1)/(self.partition.n+9))

    def classify(self,example):
        """
        this classifies an example for what label class it should be in
        example: an isntance of the example class that represents an example to be classified
        returns a string for the best label class.
        """
        #create a vairable for the list of the class probabilities
        label_class_probs=[]
        #use a for loop to find the naive bayse prob for each class of label.
        for key in self.class_counts:
            #create a list for the current class and append the value in the class counts for the current likelyhood value.
            current_class_probs=[]
            current_class_probs.append(self.class_counts[key])
            #go through each feature, and find the feature value if the feature is not numeric and otherwise see if the feature value is greater or less than the threshold for the numeric feature. 
            for feature_key in example.features:
                threshold_index=0
                if feature_key not in self.partition.numeric_features:
                    current_class_probs.append(self.feature_value_probs[key][feature_key][example.features[feature_key]])
                else:
                    current_threshold=self.thresholds[threshold_index]
                    threshold_index+=1
                    if example.features[feature_key]<=current_threshold:
                        current_class_probs.append(self.feature_value_probs[key][feature_key]["<= "+str(current_threshold)])
                    else:
                        current_class_probs.append(self.feature_value_probs[key][feature_key]["> "+str(current_threshold)])
            label_class_probs.append(math.fsum(current_class_probs))
        return list(self.class_counts)[label_class_probs.index(max(label_class_probs))]
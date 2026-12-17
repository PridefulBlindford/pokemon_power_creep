"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 12/15/2026
this holds the class for naive bayes class and finding the accuracy of naive bayes.
"""
import math
import read_files

class PokemonNB:
    def __init__(self,partition,thresholds):
        """
        this creates an instance of the PokemonNB class, which runs naive bayes for the pokemon data.
        partition: a partition of the training data
        thresholds: a dictionary mapping each numeric feature name to its threshold.
        creates an instance of the PokemonNB class. 
        """
        self.partition=partition
        self.thresholds=thresholds
        
        #use class counts to find the number in each label class.
        self.class_counts=read_files.find_class_counts(self.partition.data)
        #make separate nested dictionaries for feature value counts and log probabilities.
        self.feature_value_counts={}
        self.feature_value_probs={}
        
        for key in self.class_counts:
            self.feature_value_counts[key]={}
            self.feature_value_probs[key]={}

            #then, insert dictionaries for each feature found in the partition. 
            for feature_key in self.partition.F:
                self.feature_value_counts[key][feature_key]={}
                self.feature_value_probs[key][feature_key]={}
                #if feature not numeric, insert in the partiiton. else insert either less than or greater than the trehsold. 
                if feature_key not in self.partition.numeric_features:
                    for feature_value in self.partition.F[feature_key]:
                        self.feature_value_counts[key][feature_key][feature_value]=0
                else:
                    current_threshold=self.thresholds[feature_key]
                    self.feature_value_counts[key][feature_key]["<= "+str(current_threshold)]=0
                    self.feature_value_counts[key][feature_key]["> "+str(current_threshold)]=0
        
        #go through all examples and count each feature value per class label.
        for example in self.partition.data: 
            for f_key in self.partition.F:
                if f_key not in self.partition.numeric_features:
                    self.feature_value_counts[example.label][f_key][example.features[f_key]]+=1
                else:
                    current_threshold=self.thresholds[f_key]
                    if example.features[f_key]<=current_threshold:
                        self.feature_value_counts[example.label][f_key]["<= "+str(current_threshold)]+=1
                    else:
                        self.feature_value_counts[example.label][f_key]["> "+str(current_threshold)]+=1
        
        #for each feature value in the feature value counts dictionary, turn the count into a log probability with Laplace smoothing.
        for c_key in self.class_counts:
            for feature_key in self.partition.F:
                for feature_value_key in self.feature_value_counts[c_key][feature_key]:
                    count = self.feature_value_counts[c_key][feature_key][feature_value_key]
                    if feature_key not in self.partition.numeric_features:
                        num_values = len(self.partition.F[feature_key])
                        self.feature_value_probs[c_key][feature_key][feature_value_key]=math.log((count+1)/(self.class_counts[c_key]+num_values))
                    else:
                        self.feature_value_probs[c_key][feature_key][feature_value_key]=math.log((count+1)/(self.class_counts[c_key]+2))

        #compute log prior probabilities for each class label.
        self.class_log_priors={}
        num_classes = len(self.class_counts)
        for c_key in self.class_counts:
            self.class_log_priors[c_key]=math.log((self.class_counts[c_key]+1)/(self.partition.n+num_classes))

    def classify(self,example):
        """
        this classifies an example for what label class it should be in
        example: an instance of the example class that represents an example to be classified
        returns a string for the best label class.
        """
        label_class_probs=[]
        #loop to get naive bayes prob for each class of label.
        for key in self.class_counts:
            current_class_probs=[]
            current_class_probs.append(self.class_log_priors[key])

            # logic based on numeric vs non-numeric for each feature key
            for feature_key in example.features:
                if feature_key not in self.partition.numeric_features:
                    val = example.features[feature_key]
                    current_class_probs.append(self.feature_value_probs[key][feature_key][val])
                else:
                    current_threshold=self.thresholds[feature_key]
                    if example.features[feature_key]<=current_threshold:
                        current_class_probs.append(self.feature_value_probs[key][feature_key]["<= "+str(current_threshold)])
                    else:
                        current_class_probs.append(self.feature_value_probs[key][feature_key]["> "+str(current_threshold)])
            label_class_probs.append(math.fsum(current_class_probs))
        
        return list(self.class_counts)[label_class_probs.index(max(label_class_probs))]
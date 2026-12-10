"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 12/1/2026
this file is for running the analysis on the data itself.
"""
import read_files
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# CLASSES
################################################################################

class FeatureModel:

    def __init__(self, partition, feature,positive_label_name):
        """
        The constructor takes a partition (Partition of the training dataset) and
        a feature (string) which is the sole feature that will be used for
        predictions along with the positive label name.
        """

        self.partition=partition
        self.feature=feature
        #create a list of feature values for the given value, along with a empty dictionary for the probabilities. 
        feature_value_list=self.partition.F[self.feature]
        self.probability_dict={}
        
        #for each feature value, add a key value pair with the key being the feature value and the value being a list of the form [number positive examples, number of examples]
        for feature_value in feature_value_list:
            self.probability_dict[feature_value]=[0,0]
        
        #for each example in the data, find the key that aligns with the feature value in the example and add one to the number of examples and if the label is positive, add one to the number of positive examples.
        for example in self.partition.data:
            num_examples_list=self.probability_dict[example.features[feature]]
            num_examples_list[1]+=1
            if example.label==positive_label_name:
                num_examples_list[0]+=1
        #finally, for each key in the probability dictionary, take the list as a variable and divide the first index by the second index to get the rate of positive example for the feautre value.
        for key in feature_value_list:
            num_examples_list=self.probability_dict[key]
            if num_examples_list[1]==0:
                self.probability_dict[key]=0
            else:
                self.probability_dict[key]=num_examples_list[0]/num_examples_list[1]


    def classify(self, example, threshold):
        """
        This helper method classifies one example (Example from the test
        dataset) as -1 or 1 using the given threshold.
        """
        #find the probability of the feature value for the example, and set equal to zero if the feature value in test does not exist in the training data.
        prob=self.probability_dict.get(example.features[self.feature], 0)
        #if the probability for the feature value is greater or equal than the threshold value, set the predicted classification as positive and otherwise set the classification as negative. 
        if prob>=threshold:
            return 1
        else:
            return -1


#main
def main():
    #create the train and test partitions
    train_partition=read_files.read_train_file("pokemon_train.txt")
    test_partition=read_files.read_test_file("pokemon_test.txt",train_partition)
    #create a list of all of the feature names
    feature_names=list(train_partition.F)
    
    entropy = read_files.find_entropy(train_partition.data)
    print(entropy)

    plot_gain(train_partition)
    
    #create a list for the feature name and its corresponding auc.
    # feature_AUCs=[]
    # for feature_name in feature_names:
    #     current_curve=create_roc(train_partition,test_partition,feature_name,"8")        
    #     curve_auc=find_auc(current_curve[0],current_curve[1])
    #     feature_AUCs.append([feature_name,curve_auc])
    # feature_AUCs.sort(key=lambda elem:elem[1])
    # feature_AUCs.reverse()
    # for i in range(20):
    #     print(str(feature_AUCs[i][0])+": "+str(feature_AUCs[i][1]))

#helper functions
def plot_gain(partition):
    """
    this plots the top ten highest gain features
    partition: the partition used to calculate information gain
    """
    #get the top ten features, already sorted from greatest to least gain.
    scores = partition._information_gain()[:10]

    feature_names = []
    gains = []
    colors = []
    gradient = LinearSegmentedColormap.from_list("gain", ["green", "pink"])
    for index in range(len(scores)):
        feature_names.append(str(scores[index][0]) + " <= " + str(scores[index][2]))
        gains.append(scores[index][1])
        #space colors evenly by rank, including green and pink at the ends.
        position = index / (len(scores) - 1) if len(scores) > 1 else 0
        colors.append(gradient(position))

    plt.figure(figsize=(10, 6))
    plt.barh(feature_names, gains, color=colors)
    plt.xlabel("Information gain (bits)")
    plt.title("Top 10 features by information gain")
    plt.show()

def create_conf(feature_model,partition,threshold,positive_label_name):
    """
    create a confusion matrix for the feature.
    feature_model: an instance of a feature model that represents the current feature model being used. 
    partition: an instance of the partition object that represents the partition to be evaluated for the confusion matrix. 
    threshold: a float representing the treshold for the predicitons
    positive_label_name: a string representing the name of the label for the positve class. 
    returns a list that represents the confusion matrix.
    """
    #create variables for the true negative, false negative, true positives, and false positives and initially set all to 0. 
    num_tp=0
    num_tn=0
    num_fp=0
    num_fn=0
    
    #go through all the examples in the partition object  and use the classify method to predict the classification for each example. 
    for example in partition.data:
        predict=feature_model.classify(example,threshold)
        if predict==-1:
            if example.label!=positive_label_name:
                num_tn+=1
            else:
                num_fn+=1
        else:
            if example.label==positive_label_name:
                num_tp+=1
            else:
                num_fp+=1
    
    #return a list that has the format of the confusion matrix.
    return [[num_tn,num_fp],[num_fn,num_tp]]

def find_tpr(conf):
    """
        this finds the true positive rate, or tpr, of a feature based off a confusion matrix.
        conf: a nested list representing the confusion matrix for the feature
        returns the value for the tpr by finding the total positive examples and then divides the true positives by that value.
    """
    num_pos=conf[1][0]+conf[1][1]
    return conf[1][1]/num_pos if num_pos > 0 else 0.0

def find_fpr(conf):
    """
        this finds the false positive rate, or fpr, for the feature
        conf: a nested list representing the  values for the confusion matrix.
        returns a float representing the fpr by finding the values that have a negative label then divides the false positive labels by that value. 
    """
    num_neg=conf[0][0]+conf[0][1]
    return conf[0][1]/num_neg if num_neg > 0 else 0.0
    
def create_roc(train_partition, test_partition, feature,positive_label_name):
    """
    this creates a roc curve for a feature and plots it on a graph
    train_partition: an instance of the partition object for the training data.
    test_partition: an instance of the partition object that holds the test data
    feature: a string that holds the name of the feature to be used for creating and evaluating the single feature model. 
    positive_label_name: a string representing the name of the positve label
    returns a list of the fpr and tpr values for the feature. 
    """

    #create a model for the data and create the intial list for the threshold along with an empty list for the fpr and tpr values. 
    training_feature_model=FeatureModel(train_partition,feature,positive_label_name)
    points = 20
    threshold_values=[1.01]
    for i in range(points, -1, -1):
        threshold_values.append(i*0.05)
    fpr_values=[]
    tpr_values=[]
    
    # use a for loop to go through each threshold value and create a confusion matrix for the threshold value which classifies all the examples. 
    for threshold in threshold_values:
        current_conf=create_conf(training_feature_model,test_partition,threshold,positive_label_name)
        #compute the fpr and tpr value based off this confusion matrix and add the result to the fpr and tpr values list.
        fpr_values.append(find_fpr(current_conf))
        tpr_values.append(find_tpr(current_conf))

    return [fpr_values,tpr_values]

def find_auc(fpr_values,tpr_values):
    """
    this computes the area under a curve, or auc, for a given roc curve.
    fpr_values: a list containing the false positive rate, or fpr, values.
    tpr_values: a list containing the true positive rate, or tpr, values.
    returns a float that represents the total area under the given curve. 
    """
    if len(fpr_values) != len(tpr_values) or len(fpr_values) < 2:
        return 0
    #create a variable for the total auc to be returned, along with setting the current fpr and tpr both to 0. 
    total_auc=0
    # sort the tpr and fpr values while maintaining pairing
    points = sorted(zip(fpr_values, tpr_values))
    for i in range(len(points) - 1):
        fpr1, tpr1 = points[i]
        fpr2, tpr2 = points[i + 1]
        
        # difference in fpr times average tpr
        total_auc += (fpr2 - fpr1) * (tpr1 + tpr2) * 0.5

    #return the total auc variable. 
    return total_auc


if __name__ == "__main__":
    main()

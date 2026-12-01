"""

Author(s): Nathanael Ogden
Date: 12/1/2026
this file is for running the analysis on the data itself.
"""
# CLASSES
################################################################################

class FeatureModel:

    def __init__(self, partition, feature):
        """
        The constructor takes a partition (Partition of the training dataset) and
        a feature (string) which is the sole feature that will be used for
        predictions.
        """
        self.partition=partition
        self.feature=feature
        #create a list of feature values for the given value, along with a empty dictionary for the probabilities. 
        feature_value_list=self.partition.F[self.feature]
        self.probability_dict={}
        #for each feature value, add a key value pair with the key being the feature value and the value being a list of the form [number positive examples, number of examples]
        for i in range(len(feature_value_list)):
            self.probability_dict[feature_value_list[i]]=[0,0]
            #for each example in the data, find the key that aligns with the feature value in the example and add one to the number of examples and if the label is positive, add one to the number of positive examples.
        for i in range(len(self.partition.data)):
            num_examples_list=self.probability_dict[self.partition.data[i].features[feature]]
            num_examples_list[1]=num_examples_list[1]+1
            if self.partition.data[i].label==1:
                num_examples_list[0]=num_examples_list[0]+1
#finally, for each key in the probability dictionary, take the list as a variable and divide the first index by the second index to get the rate of positive example for the feautre value.
        for i in range(len(feature_value_list)):
            num_examples_list=self.probability_dict[feature_value_list[i]]
            if num_examples_list[1]==0:
                self.probability_dict[feature_value_list[i]]=0
            else:
                self.probability_dict[feature_value_list[i]]=num_examples_list[0]/num_examples_list[1]


    def classify(self, example, threshold):
        """
        This helper method classifies one example (Example from the test
        dataset) as -1 or 1 using the given threshold.
        """
        #find the probability of the feature value for theexample.
        feature_value_probability=self.probability_dict[example.features[self.feature]]
        #if the probability for the feature value is greater or equal than the threshold value, set the predicted classification as positive and otherwise set the classification as negative. 
        if feature_value_probability>=threshold:
            return 1
        else:
            return -1
#helper functions
def create_confusion_matrix(feature_model,partition,threshold):
    """
        create a confusion matrix for the feature.
        feature_model: an instance of a feature model that represents the current feature model being used. 
        partition: an instance of the partition object that represents the partition to be evaluated for the confusion matrix. 
        threshold: a float representing the treshold for the predicitons
        returns a list that represents the confusion matrix.
    """
    #create variables for the true negative, false negative, true positives, and false positives and initially set all to 0. 
    num_true_pos=0
    num_true_neg=0
    num_false_pos=0
    num_false_neg=0
    #go through all the examples in the partition object  and use the classify method to predict the classification for each example. 
    for i in range(len(partition.data)):
        predicted_classification=feature_model.classify(partition.data[i],threshold)
        #if the predicted label is -1, check to see if the actual label is also -1 and if so add 1 to true negative and otherwise add 1 to false negative. 
        if predicted_classification==-1:
            if partition.data[i].label==-1:
                num_true_neg=num_true_neg+1
            #if the label is predicted to be 1, if the actual able is 1 add one to the true positive value and otherwise add one to the false positive value. 
            else:
                num_false_neg=num_false_neg+1
        else:
            if partition.data[i].label==1:
                num_true_pos=num_true_pos+1
                
            else:
                num_false_pos=num_false_pos+1
    #return a list that has the format of the confusion matrix.
    return [[num_true_neg,num_false_pos],[num_false_neg,num_true_pos]]


def find_accuracy(confusion_matrix):
    """
        this finds the value for the accuracy based on the confusion matrix.
        confusion_matrix: a nested list that represents the confusion matrix for the feature. 
        returns a float representing the accuracy value 
    """
    #find the accurate values on the diagonal positions and find the number of examples based on the total of the values in the confusion matrix, then divide the two values.
    num_accurate=confusion_matrix[0][0]+confusion_matrix[1][1]
    num_examples=confusion_matrix[0][0]+confusion_matrix[0][1]+confusion_matrix[1][0]+confusion_matrix[1][1]
    return num_accurate/num_examples

def find_tpr(confusion_matrix):
    """
        this finds the true positive rate, or tpr, of a feature based off a confusion matrix.
        confusion_matrix: a nested list representing the confusion matrix for the feature
        returns the value for the tpr by finding the total positive examples and then divides the true positives by that value.
    """
    num_positive=confusion_matrix[1][0]+confusion_matrix[1][1]
    return confusion_matrix[1][1]/num_positive

def find_fpr(confusion_matrix):
    """
        this finds the false positive rate, or fpr, for the feature
        confusion_matrix: a nested list representing the  values for the confusion matrix.
        returns a float representing the fpr by finding the values that have a negative label then divides the false positive labels by that value. 
    """
    num_negative=confusion_matrix[0][0]+confusion_matrix[0][1]
    return confusion_matrix[0][1]/num_negative

    
    

    
def main():
    return
if __name__ == "__main__":
    main()

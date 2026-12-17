"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 12/1/2026
this file is for running the analysis on the data itself.
"""
import read_files
import numpy as np
import math
import pokemon_NB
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
    #print(entropy)
    acc, nb_model = run_entropy_nb(train_partition,test_partition,entropy)
    print("Accuracy of naive bayes model: " + str(acc))

    # plot_gain(train_partition)
    # plot_nb_conf(nb_model, test_partition)
    plot_nb_top_gain(nb_model, test_partition)
    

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
    plt.savefig("figures/infogain.png")
    plt.show()

def plot_nb_conf(nb_model, test_partition):
    """
    this plots the confusion matrix of the naive bayes model
    nb_model: the trained naive bayes model
    test_partition: the testing data
    """
    
    generations = sorted(nb_model.class_counts.keys())
    
    # build the empty matrix
    matrix = np.zeros((len(generations), len(generations)), dtype=int)

    # run the model on the test data
    for example in test_partition.data:
        predicted = nb_model.classify(example)
        actual_index = generations.index(example.label)
        pred_index = generations.index(predicted)
        matrix[actual_index][pred_index] += 1


    # matplotlib fancy stuff
    plt.imshow(matrix, cmap="Blues")
    plt.colorbar(label="Number of Test Pokemon")
    plt.xticks(range(len(generations)), generations)
    plt.yticks(range(len(generations)), generations)
    plt.xlabel("Predicted Generation")
    plt.ylabel("Actual Generation")
    plt.title("Naive Bayes Confusion Matrix")

    # plan out printed result
    counts = []

    # add in the numbers
    for row in range(len(generations)):
        for col in range(len(generations)):
            plt.text(col, row, str(matrix[row][col]), ha="center", va="center")
        pred_row = sum(matrix[:, row])
        actual_row = sum(matrix[row, :])
        counts.append([pred_row, actual_row])
    # print out results
    for i in range(len(counts)):
            print("Generation " + str(i+1) + ": " + str(counts[i][0]) + " predicted, " + str(counts[i][1]) + " actual.")
        
    plt.savefig("figures/nb_confusion.png")
    plt.show()

def plot_nb_top_gain(nb_model, train_partition):
    """
    this plots how the top info gain features work in naive bayes
    nb_model: the trained naive bayes model
    test_partition: the testing data
    """

    gens = sorted(nb_model.class_counts.keys())
    info_gain_scores = train_partition._information_gain()

    # keep top 5 features that are numeric
    top = []
    for score in info_gain_scores:
        if score[2] is not None:
            top.append(score)
        if len(top) >= 5:
            break

    # get probabilities back from log vals
    for feature_name, unused1, unused2 in top:
        thresh = nb_model.thresholds[feature_name]
        value_key = "> " + str(thresh)
        probs = []
        for gen in gens:
            prob = math.exp(nb_model.feature_value_probs[gen][feature_name][value_key])
            probs.append(prob)
        plt.plot(gens, probs, marker="o", label=feature_name + " > " + str(thresh))

    # set up the plot
    plt.xlabel("Generation")
    plt.ylabel("P(feature > threshold | Generation)")
    plt.title("Naive Bayes for Top Information Gain Features")
    plt.legend()
    plt.savefig("figures/nb_trends.png")
    plt.show()

def find_combinations(combo_list):
    """
    this finds the combinations of a nested list based off the indicies of each sub list.
    combo_list: a nsested list representing the different things that the combiantions need to be found.
    returns a nested list of combinations where each sub list is a list of integers where each index is the index for the sub list of the given list.
    """
    #create a list for all of the combos
    all_combos=[]
    #create a list that holds the values to be checked for each slot in the combo string and a vairable for the total number of combinations.
    combo_values=[1]
    num_combinations=1
    for i in range(len(combo_list)-1):
        num_combinations*=len(combo_list[i])
        combo_values.append(num_combinations)
    num_combinations*=len(combo_list[-1])
        #for each possible combination, use a for loop to find a string where each value represents the index in each sub list.
    for i in range(num_combinations):
        #create a combo_number variable for the combo number, a current combo variable for the string to be added to the list, and a current combo value variable for the current number to be compared to along with which slot is being used as a pointer. 
        combo_num=i
        current_combo=""
        pointer=len(combo_values)-1
        combo_value=combo_values[pointer]
        #use a while loop to see what values to place until the pointer has hit zero and is therefore at the last combo value to be placed into the combo string.. 
        while pointer>=0:
            #if the current number is less than the current combo value add zero to the string, then move pointer one over to he left and set the combo value equal to the pointers lot in the combo values list..
            if combo_num<combo_value:
                current_combo+="0 "
                pointer-=1
                combo_value=combo_values[pointer]
            #otherwise, find the number to be added to the string using integer divison then mod the combo number to find the new value, and then move the pointer one slot to left and set the combo value variable equal to the pointer slot in the combo values list.
            else:
                current_combo+=(str(int(combo_num/combo_value))+" ")
                combo_num=combo_num%combo_value
                pointer-=1
                combo_value=combo_values[pointer]
        all_combos.append(current_combo)

    #then, turn each string in the all combos list into a list using split.
    for j in range(len(all_combos)):
        all_combos[j]=all_combos[j].split(" ").reverse()[1:]
    return all_combos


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

def run_nb(train_partition,test_partition):
    """
    this runs naive bayse on the pokemon data set to find the accuracy of naive bayse on the best splits of meric features.
    train_partition: a partition object instance for the training data
    test_partiton: a parititon object instance for the test data
    returns a list out the best splits along with accuracy
    """
    #create a list for the values of the numeric features
    numeric_feature_values=[]
    for feature_key in train_partition.F:
        if feature_key in train_partition.numeric_features:
            current_numeric_feature_values= sorted({example.features[feature_key] for example in train_partition.data})
            numeric_feature_values.append(current_numeric_feature_values)

    #next, find all the threshold values based off this.
    threshold_values=[]
    #use a for loop for each sub list to find the tresholds and add thetresholds into the list.
    for numeric_feature_value in numeric_feature_values:
        threshold_value=[]
        for i in range(len(numeric_feature_value)-1):
            left=numeric_feature_value[i]
            right=numeric_feature_value[i+1]
            threshold=(left+right)/2
            threshold_value.append(threshold)
        threshold_values.append(threshold_value)
    total_thresholds=1
    for i in range(len(threshold_values)):
        total_thresholds*=len(threshold_values[i])
    print(total_thresholds)
    #fintotal_thresholds*=threshold_valued the possible combinations of values. 
    possible_combinations=find_combinations(threshold_values)
    #make variables for the best model and the best accuracy
    best_model=None
    best_accuracy=0
    #use a for loop to go through all of the possible combinations of the thresholds found.
    for combination in possible_combinations:
        #for each value in the combination, find its corresponding value in the nested threshold values list and add it ot the current thresholds list and use that to create a PokemonNB model instance.
        current_thresholds=[]
        for i in range(len(combination)):
            current_thresholds.append(threshold_values[i][int(combination[i])])
        current_model=pokemon_NB.PokemonNB(train_partition,current_thresholds)
        #go through all of the test data examples and find the number that are accurate, and divide this number by the total amount of test examples to get the current accuracy vlaue and see if this is the new best accuracy value.
        num_accurate=0
        for example in test_partition.data:
            if example.label==current_model.classify(example):
                num_accurate+=1

        current_accuracy=num_accurate/test_partition.n
        if current_accuracy>best_accuracy:
            best_accuracy=current_accuracy
            best_model=current_model

    #return the best model and accuracy
    return (best_model.thresholds,best_accuracy)

def run_entropy_nb(train_partition,test_partition,entropy):
    """
    this runs pokemon nb with thresholds based off which splits give the most info gain based off the main entropy value.
    train_partition: an instance of the partition object  that representts the training data.
    test_partition: an instance of the partition object that represent the test data
    entropy: a float for main entorpy.
    returns a flot of the accuracy value.
    """
    thresholds={}
    #for each numeric value, find the best threshold based off info gain and add it to the thresholds dictionary.
    for numeric_feature in train_partition.numeric_features:
        current_gain,current_threshold=train_partition._numeric_information_gain(numeric_feature,entropy)
        thresholds[numeric_feature]=current_threshold
    
    #create a nb model using these thresholds
    nb_model=pokemon_NB.PokemonNB(train_partition,thresholds)
    
    #find the number of accurate predicitons by using a for loop to go through the examples in the test data and see how many predicitons form the model are correct.
    num_accurate=0
    for example in test_partition.data:
        if example.label==nb_model.classify(example):
            num_accurate+=1
    accuracy=num_accurate/test_partition.n
    
    return (accuracy, nb_model)

if __name__ == "__main__":
    main()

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

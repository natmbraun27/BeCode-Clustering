# BeCode Clustering
## Overview
I worked on this project with Professor Zhaochen Gu and Yuyao Yang, a graduate student at UIC. This project is a Python program which uses PCA dimension reduction and K-Means clustering to determine which students are most similar to each other based on data collected about how they completed a certain coding project. First, the data is scaled and PCA is used to reduce the number of dimensions in the data to 3. Then, the best number of clusters is determined by comparing the squared standard error in a given clustering to the number of clusters in that clustering. Finally, the data is clustered with K-Means and a graph is output to visualize the groups created. This was how we determined which learning styles students fall into for our poster, BeCode: Understanding Student Programming Patterns through Process-Level Evidence.
## How to Use
1. Download the clusterer.py file.
2. Open clusterer.py in any program that runs Python files, such as VSCode or Google CoLab.
3. Replace "data.csv" with a CSV file containing whatever data you would like to cluster.
4. Run clusterer.py using the terminal or run button, depending on what is available to you.
5. Determine the appropriate number of clusters based on where the SSE vs. Clusters graph has an "elbow" (see below video)
6. Change n_clusters to the appropriate number.
7. Run clusterer.py and see your clusters!

[![Clusterer Tutorial](https://img.youtube.com/vi/L4NP6bH9B18/0.jpg)](https://www.youtube.com/watch?v=L4NP6bH9B18)

## Reflections
This project is the result of several weeks of research, trial, and error. I read up on different dimension reduction options, like PCA and UMAP, as well as different clustering options, like K-Means, DBSCAN, and HDBSCAN. We weighed the pros and cons of each algorithm and tried several different combinations of algorithms to find what suited our needs best. We initially tried DBSCAN and HDBSCAN, but since they automatically determine the number of clusters they didn't quite give the level of detail we were looking for. Similarly, we started out with UMAP dimension reduction, but found that we had better control over the precision of the results using PCA. Additionally, there was a lot of trial and error with the data we used. We had to decided how to standardize our data and which variables were worth keeping and which weren't providing valuable information. In the end, we landed on this program. This project was definitely a challenge, but it was an enjoyable one. 
## Conclusion
To conclude, this project provided a lot of insight into machine learning and led to valuable conclusions about student behavior. The findings were submitted to the 2027 SIGCSE Technical Symposium as a poster. Keep a lookout for BeCode: Understanding Student Programming Patterns through Process-Level Evidence on their website for further reading about this project.

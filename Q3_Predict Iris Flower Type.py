from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

#importing the iris dataset
iris = load_iris()
X, y = iris.data, iris.target

#splitting the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#training the KNN classifier
knn = KNeighborsClassifier(n_neighbors=3)  
knn.fit(X_train, y_train)

#predicting the flower type for the test set
sample = [[5.1, 3.5, 1.4, 0.2]]  # Example input
predicted_flower_type = knn.predict(sample)
print(f"Predicted class: {iris.target_names[predicted_flower_type[0]]}")
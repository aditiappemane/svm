
import numpy as np

def plot_decision_boundary(model, X, y, title):
    x_min, x_max = X[:, 0].min()-1, X[:, 0].max()+1
    y_min, y_max = X[:, 1].min()-1, X[:, 1].max()+1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.01),
                         np.arange(y_min, y_max, 0.01))
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    plt.contourf(xx, yy, Z, alpha=0.3)
    sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=y, edgecolor='k', palette='coolwarm')
    plt.title(title)
    plt.xlabel("Age (Standardized)")
    plt.ylabel("Estimated Salary (Standardized)")
    plt.show()

# Plot for both models
plot_decision_boundary(model_linear, X_scaled, y, "SVM with Linear Kernel")
plot_decision_boundary(model_rbf, X_scaled, y, "SVM with RBF Kernel")

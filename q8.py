
for gamma_value in [0.1, 1, 10]:
    model = SVC(kernel='rbf', gamma=gamma_value)
    model.fit(X_train, y_train)
    print(f"\nGamma = {gamma_value}")
    plot_decision_boundary(model, X_scaled, y, f"RBF Kernel with gamma={gamma_value}")

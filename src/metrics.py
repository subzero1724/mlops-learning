def calculate_accuracy(y_true, y_pred):
    if len(y_true) != len(y_pred):
        raise ValueError("Data length must be equal")
    
    if len(y_true) == 0:
        raise ValueError("Dataset cannot be empty")
    
    correct = sum(
        true == pred
        for true, pred in zip(y_true,y_pred)
    )
    
    return correct /len(y_true)
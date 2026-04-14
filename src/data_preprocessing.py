import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

def load_data(path):
    columns = [
        "duration","protocol_type","service","flag","src_bytes","dst_bytes",
        "land","wrong_fragment","urgent","hot","num_failed_logins","logged_in",
        "num_compromised","root_shell","su_attempted","num_root","num_file_creations",
        "num_shells","num_access_files","num_outbound_cmds","is_host_login",
        "is_guest_login","count","srv_count","serror_rate","srv_serror_rate",
        "rerror_rate","srv_rerror_rate","same_srv_rate","diff_srv_rate",
        "srv_diff_host_rate","dst_host_count","dst_host_srv_count",
        "dst_host_same_srv_rate","dst_host_diff_srv_rate",
        "dst_host_same_src_port_rate","dst_host_srv_diff_host_rate",
        "dst_host_serror_rate","dst_host_srv_serror_rate",
        "dst_host_rerror_rate","dst_host_srv_rerror_rate","label"
    ]
    """
    Load the dataset from the specified path.
    
    Args:
        path (str): The path to the dataset file.
        columns (list): A list of column names for the dataset.
        
    Returns:
        pd.DataFrame: The loaded dataset.
    """
    df = pd.read_csv(path, names=columns)
    return df

def clean_data(df):
    """
    Clean the dataset by removing duplicates and filling missing values.
    
    Args:
        df (pd.DataFrame): The dataset to clean.
        
    Returns:
        pd.DataFrame: The cleaned dataset.
    """
    df.drop_duplicates(inplace=True)
    df.fillna(0, inplace=True)
    return df

def encode_features(df):
    le = LabelEncoder()

    for col in df.select_dtypes(include=['object']).columns:
        df[col] = le.fit_transform(df[col])

    return df

def scale_features(df):
    scaler = StandardScaler()
    features = df.drop("label", axis=1)
    scaled = scaler.fit_transform(features)

    return scaled, df["label"]
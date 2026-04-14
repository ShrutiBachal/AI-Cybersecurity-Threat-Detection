import matplotlib.pyplot as plt
import seaborn as sns

def plot_distribution(y):
    sns.countplot(x=y)
    plt.title("Attack vs Normal Distribution")
    plt.savefig("outputs/graphs/distribution.png")
    plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


plt.style.use("fivethirtyeight")
sns.set_theme(style="whitegrid")


# -----------------------------------------------------
# Sales Trend Across Time
# -----------------------------------------------------
def sales_trend(df_new):

    sales_across_time = (
        df_new.groupby("Date", as_index=False)["Weekly_Sales"]
        .sum()
    )

    plt.figure(figsize=(20, 5))

    plt.plot(
        sales_across_time["Date"],
        sales_across_time["Weekly_Sales"],
        linewidth=2
    )

    plt.title("Weekly Sales Across Time")

    plt.xlabel("Date")

    plt.ylabel("Weekly Sales")

    plt.tight_layout()

    plt.show()


# -----------------------------------------------------
# Yearly Sales
# -----------------------------------------------------
def yearly_sales(df_new):

    yearly_sales = (
        df_new.groupby(df_new["Date"].dt.year)["Weekly_Sales"]
        .sum()
        .div(1000000)
        .reset_index()
    )

    plt.figure(figsize=(8,5))

    sns.barplot(
        data=yearly_sales,
        x="Date",
        y="Weekly_Sales",
        hue="Date",
        palette="rocket",
        legend=False
    )

    plt.title("Sum of Weekly Sales per Year")

    plt.xlabel("Year")

    plt.ylabel("Weekly Sales (Millions)")

    plt.tight_layout()

    plt.show()


# -----------------------------------------------------
# Monthly Sales
# -----------------------------------------------------
def monthly_sales(df_new):

    monthly_sales = (
        df_new.groupby(df_new.Date.dt.month)["Weekly_Sales"]
        .sum()
        /1000000
    )

    plt.figure(figsize=(12,5))

    sns.barplot(
        x=monthly_sales.index,
        y=monthly_sales.values,
        palette="flare"
    )

    plt.xlabel("Month")

    plt.ylabel("Weekly Sales (Millions)")

    plt.title("Sum of Weekly Sales per Month")

    plt.tight_layout()

    plt.show()


# -----------------------------------------------------
# CPI Trend
# -----------------------------------------------------
def cpi_trend(df_new):

    cpi_across_time = (
        df_new.groupby(
            "Date",
            as_index=False
        )["CPI"]
        .mean()
    )

    plt.figure(figsize=(20,5))

    plt.plot(
        cpi_across_time["Date"],
        cpi_across_time["CPI"],
        linewidth=2,
        color="green"
    )

    plt.xlabel("Date")

    plt.ylabel("Average CPI")

    plt.title("Average CPI Across Time")

    plt.tight_layout()

    plt.show()


# -----------------------------------------------------
# Top 5 Sales Dates
# -----------------------------------------------------
def top_sales_dates(df_new):

    sales_across_time = (
        df_new.groupby(
            "Date",
            as_index=False
        )["Weekly_Sales"]
        .sum()
    )

    top5 = sales_across_time.sort_values(
        "Weekly_Sales",
        ascending=False
    )

    return top5.head(5)

def store_sales(df_new):
    stores_sales = (
        df_new.groupby("Store", as_index=False)["Weekly_Sales"]
        .sum()
    )

    stores_sales["Weekly_Sales"] /= 1000000

    plt.figure(figsize=(18,6))

    sns.barplot(
        data=stores_sales,
        x="Store",
        y="Weekly_Sales",
        hue="Store",
        palette="rocket",
        legend=False
    )

    plt.title("Sum of Weekly Sales per Store")
    plt.xlabel("Store")
    plt.ylabel("Weekly Sales (Millions)")
    plt.tight_layout()
    plt.show()


def type_sales(df_new):
    type_sales = (
        df_new.groupby("Type", as_index=False)["Weekly_Sales"]
        .sum()
    )

    type_sales["Weekly_Sales"] /= 1000000

    plt.figure(figsize=(6,5))

    sns.barplot(
        data=type_sales,
        x="Type",
        y="Weekly_Sales",
        hue="Type",
        palette="rocket",
        legend=False
    )

    plt.title("Weekly Sales by Store Type")
    plt.xlabel("Store Type")
    plt.ylabel("Weekly Sales (Millions)")
    plt.tight_layout()
    plt.show()


def department_sales(df_new):
    dept_sales = (
        df_new.groupby("Dept", as_index=False)["Weekly_Sales"]
        .sum()
    )

    dept_sales["Weekly_Sales"] /= 1000000

    plt.figure(figsize=(20,6))

    sns.barplot(
        data=dept_sales,
        x="Dept",
        y="Weekly_Sales",
        hue="Dept",
        palette="rocket",
        legend=False
    )

    plt.title("Weekly Sales by Department")
    plt.xlabel("Department")
    plt.ylabel("Weekly Sales (Millions)")
    plt.tight_layout()
    plt.show()


def correlation_heatmap(df_new):
    corr = df_new.copy()

    corr = corr.select_dtypes(include=["number"])

    plt.figure(figsize=(16,8))

    sns.heatmap(
        corr.corr(),
        annot=True,
        cmap="BrBG",
        vmin=-1,
        vmax=1
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()


def datewise_analysis(df_new, sales_df):

    data_date = df_new.groupby("Date").agg({
        "Temperature":"mean",
        "Fuel_Price":"mean",
        "IsHoliday":"sum",
        "CPI":"mean",
        "Unemployment":"mean"
    })

    data_date = data_date.sort_index()

    temp_date_data = data_date[:'2012-12-10']

    data_sales_date = sales_df.groupby("Date").agg({
        "Weekly_Sales":"sum"
    })

    data_sales_date.sort_index(inplace=True)

    data_sales_date["Weekly_Sales"] /= 1000000

    data = pd.merge(
        data_sales_date,
        temp_date_data,
        left_index=True,
        right_index=True,
        how="left"
    )

    data["IsHoliday"] = data["IsHoliday"].apply(
        lambda x: True if x == 45 else False
    )

    fig, ax = plt.subplots(
        5,
        1,
        figsize=(15,10),
        sharex=True
    )

    data["Weekly_Sales"].plot(ax=ax[0], title="Weekly Sales")
    data[data.IsHoliday]["Weekly_Sales"].plot(
        marker="D",
        ax=ax[0]
    )

    data["Temperature"].plot(ax=ax[1], title="Temperature")
    data["Fuel_Price"].plot(ax=ax[2], title="Fuel Price")
    data["CPI"].plot(ax=ax[3], title="CPI")
    data["Unemployment"].plot(ax=ax[4], title="Unemployment")

    plt.tight_layout()
    plt.show()
    
from sklearn.preprocessing import MinMaxScaler
from scipy.stats import skew
import numpy as np


def preprocess_data(final_df):

    df = final_df.copy()

    markdown_cols = [
        "MarkDown1",
        "MarkDown2",
        "MarkDown3",
        "MarkDown4",
        "MarkDown5",
    ]

    # Fill missing values with median
    for col in markdown_cols:
        df[col] = df[col].fillna(df[col].median())

    # Normalize Weekly Sales
    scaler = MinMaxScaler()

    df["Weekly_Sales_normalized"] = scaler.fit_transform(
        df[["Weekly_Sales"]]
    )

    # Square Root Transformation
    df["Sales_sqrt"] = np.sqrt(df["Weekly_Sales_normalized"])

    return df


def markdown_kde(df):

    features = [
        "MarkDown1",
        "MarkDown2",
        "MarkDown3",
        "MarkDown4",
        "MarkDown5",
    ]

    fig, axes = plt.subplots(3, 2, figsize=(15, 10))
    axes = axes.flatten()

    for i, feature in enumerate(features):
        sns.kdeplot(data=df, x=feature, ax=axes[i])
        axes[i].set_title(feature)

    axes[-1].axis("off")

    plt.tight_layout()
    plt.show()


def markdown_histograms(df):

    features = [
        "MarkDown1",
        "MarkDown2",
        "MarkDown3",
        "MarkDown4",
        "MarkDown5",
    ]

    fig, axes = plt.subplots(3, 2, figsize=(15, 10))
    axes = axes.flatten()

    for i, feature in enumerate(features):
        sns.histplot(
            data=df,
            x=feature,
            kde=True,
            ax=axes[i]
        )

        axes[i].set_title(feature)

    axes[-1].axis("off")

    plt.tight_layout()
    plt.show()


def markdown_violin(df):

    features = [
        "MarkDown1",
        "MarkDown2",
        "MarkDown3",
        "MarkDown4",
        "MarkDown5",
    ]

    fig, axes = plt.subplots(3, 2, figsize=(15, 10))
    axes = axes.flatten()

    for i, feature in enumerate(features):
        sns.violinplot(
            data=df,
            x=feature,
            ax=axes[i]
        )

        axes[i].set_title(feature)

    axes[-1].axis("off")

    plt.tight_layout()
    plt.show()


def sales_distribution(df):

    print("Skewness :", skew(df["Sales_sqrt"]))

    features = [
        "Weekly_Sales",
        "Weekly_Sales_normalized",
        "Sales_sqrt"
    ]

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.flatten()

    for i, feature in enumerate(features):

        sns.histplot(
            data=df,
            x=feature,
            kde=True,
            ax=axes[i]
        )

        axes[i].set_title(feature)

    axes[-1].axis("off")

    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(8,5))
    plt.hist(df["Weekly_Sales"])
    plt.title("Original Weekly Sales")
    plt.show()

    plt.figure(figsize=(8,5))
    plt.hist(df["Sales_sqrt"])
    plt.title("Square Root Transformed Sales")
    plt.show()
    
def feature_distributions(cluster_df):

    import seaborn as sns
    import matplotlib.pyplot as plt

    cols = [
        'Weekly_Sales_normalized sqrt',
        'MarkDown1_normalized sqrt',
        'MarkDown2_normalized sqrt',
        'MarkDown3_normalized sqrt',
        'MarkDown4_normalized sqrt',
        'MarkDown5_normalized sqrt',
        'CPI_normalized sqrt',
        'Size_normalized sqrt',
        'Temperature_normalized sqrt',
        'Fuel_Price_normalized',
        'Unemployment_normalized'
    ]

    for col in cols:
        if col in cluster_df.columns:
            sns.histplot(cluster_df[col], kde=True)
            plt.title(f"Square Root Transformed Distribution - {col}")
            plt.xlabel(col)
            plt.ylabel("Frequency")
            plt.show()


def store_pca_variance(store_df):

    import matplotlib.pyplot as plt
    import numpy as np
    from sklearn.decomposition import PCA

    pca = PCA()

    pca.fit(store_df)

    plt.figure(figsize=(8,5))

    plt.plot(
        np.cumsum(pca.explained_variance_ratio_),
        marker="o"
    )

    plt.xlabel("Number of Components")
    plt.ylabel("Cumulative Explained Variance")
    plt.title("PCA Variance Explained")
    plt.grid(True)

    plt.show()


def store_elbow_curve(df_pca):

    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans

    wcss=[]

    for i in range(1,11):
        km = KMeans(
            n_clusters=i,
            random_state=20
        )

        km.fit(df_pca)
        wcss.append(km.inertia_)


    plt.figure(figsize=(8,5))

    plt.plot(
        range(1,11),
        wcss,
        marker="o"
    )

    plt.xlabel("Number of Clusters")
    plt.ylabel("WCSS")
    plt.title("Elbow Curve")

    plt.show()


def store_cluster_visualization(df_pca):

    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans
    import numpy as np


    kmeans = KMeans(
        n_clusters=4,
        random_state=42
    )

    labels = kmeans.fit_predict(df_pca)


    plt.figure(figsize=(10,6))


    for cluster in np.unique(labels):

        plt.scatter(
            df_pca[labels==cluster,0],
            df_pca[labels==cluster,1],
            label=f"Cluster {cluster}"
        )


    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.title("Store Segmentation using PCA + KMeans")
    plt.legend()

    plt.show(block=True)
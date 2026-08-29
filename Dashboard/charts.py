import plotly.express as px

def transaction_status(df):
    # Note: If your terminal shows 'Transaction_Status' or 'status', update names below to match!
    fig = px.pie(
        df,
        names="Transaction Status",
        title="Transaction Status Distribution"
    )
    return fig

def transaction_type_distribution(df):
    transaction_summary = df.groupby("Transaction Type")["Transaction Amount"].sum().reset_index()

    fig = px.bar(
        transaction_summary,
        x="Transaction Type",
        y="Transaction Amount",
        color="Transaction Type",
        title="Transaction Type Distribution"
    )
    return fig

def daily_transaction_trend(df):
    daily_df = df.groupby("Date")["Transaction ID"].count().reset_index()

    daily_df.rename(
        columns={"Transaction ID": "Total Transactions"},
        inplace=True
    )

    fig = px.line(
        daily_df,
        x="Date",
        y="Total Transactions",
        title="Daily Transaction Trend"
    )
    return fig

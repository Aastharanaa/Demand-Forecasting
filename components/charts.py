import plotly.express as px

# ==========================================================
# Common Professional Theme
# ==========================================================

def style_chart(fig):

    fig.update_layout(

        template="plotly_white",

        height=460,

        paper_bgcolor="#161616",

        plot_bgcolor="#161616",

        title=dict(
            x=0.5,
            xanchor="center",
            font=dict(
                family="Poppins",
                size=28,
                color="#F8FAFC"
            )
        ),

        font=dict(
            family="Poppins",
            size=13,
            color="#F8FAFC"
        ),

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        hoverlabel=dict(
            bgcolor="#0F172A", 
            bordercolor="#2563EB",
            font=dict(
                family="Poppins",
                size=13,
                color="white"
            )
        ),

        xaxis=dict(
            showgrid=False,
            linecolor="#CBD5E1",
            tickfont=dict(
                size=15,
                color="#E2E8F0"
            )
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="#E5E7EB",
            zeroline=False,
            tickfont=dict(
                size=15,
                color="#E2E8F0"
            )
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            orientation="h",
            y=1.08,
            x=1,
            xanchor="right",
            font=dict(
                size=15,
                color="#F8FAFC"
            )
        )
    )

    return fig


# ==========================================================
# Line Chart
# ==========================================================

def line_chart(df, x, y, title):

    fig = px.line(
        df,
        x=x,
        y=y,
        title=title,
        markers=True,
        color_discrete_sequence=["#2563EB"]
    )

    fig.update_traces(

        line=dict(
            width=4
        ),

        marker=dict(
            size=8,
            color="#2563EB",
            line=dict(
                color="white",
                width=2
            )
        ),

        hovertemplate="<b>%{x}</b><br>%{y:,.2f}<extra></extra>"

    )

    return style_chart(fig)


# ==========================================================
# Bar Chart
# ==========================================================

def bar_chart(df, x, y, title):

    fig = px.bar(

        df,

        x=x,

        y=y,

        title=title,

        color=y,

        color_continuous_scale="Purples"

    )

    fig.update_traces(

        marker_line_width=0,

        hovertemplate="<b>%{x}</b><br>%{y:,.2f}<extra></extra>"

    )

    fig.update_coloraxes(
        showscale=False
    )

    return style_chart(fig)


# ==========================================================
# Scatter Chart
# ==========================================================

def scatter_chart(df, x, y, title):

    fig = px.scatter(

        df,

        x=x,

        y=y,

        title=title,

        color=y,

        color_continuous_scale="Viridis",

        opacity=0.8

    )

    fig.update_traces(

        marker=dict(
            size=10,
            line=dict(
                color="white",
                width=1.5
            )
        ),

        hovertemplate="<b>%{x}</b><br>%{y:,.2f}<extra></extra>"

    )

    fig.update_coloraxes(
        showscale=False
    )

    return style_chart(fig)
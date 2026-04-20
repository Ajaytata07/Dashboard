import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Olympic Games Dashboard",
    layout="wide"
)

# ── COLOUR PALETTE ──────────────────────────────────────────────
GOLD   = "#D4A017"
SILVER = "#9E9E9E"
BRONZE = "#8D6E63"
NAVY   = "#0D1B2A"
ACCENT = "#1565C0"
BG     = "#F2F4F7"
WHITE  = "#FFFFFF"
MUTED  = "#6B7280"
BORDER = "#DDE3EA"

# ── EMBEDDED DATA ───────────────────────────────────────────────
MEDALS_ALL = pd.DataFrame({
    "Country": ["USA","Soviet Union","Germany","UK","France","Italy",
                "Sweden","Australia","Canada","Hungary"],
    "Gold":   [1022, 440, 275, 263, 212, 206, 144, 147, 64, 175],
    "Silver": [794,  357, 272, 295, 241, 178, 160, 163, 102, 147],
    "Bronze": [822,  213, 390, 325, 326, 358, 177, 171, 136, 189],
})
MEDALS_ALL["Total"] = MEDALS_ALL[["Gold","Silver","Bronze"]].sum(axis=1)

MEDALS_SUMMER = pd.DataFrame({
    "Country": ["USA","Soviet Union","Germany","UK","France","Italy",
                "Australia","Sweden","Hungary","Romania"],
    "Gold":   [976, 395, 245, 245, 202, 198, 147, 143, 170, 82],
    "Silver": [760, 319, 248, 276, 231, 166, 163, 156, 145, 95],
    "Bronze": [736, 195, 363, 320, 312, 336, 172, 174, 174, 118],
})
MEDALS_SUMMER["Total"] = MEDALS_SUMMER[["Gold","Silver","Bronze"]].sum(axis=1)

MEDALS_WINTER = pd.DataFrame({
    "Country": ["Norway","USA","Austria","Germany","Finland",
                "Sweden","Canada","Switzerland","Netherlands","Italy"],
    "Gold":   [148, 105, 64, 92, 43, 57, 73, 55, 45, 40],
    "Silver": [133, 113, 81, 91, 63, 46, 64, 46, 44, 36],
    "Bronze": [124, 90,  87, 74, 61, 55, 62, 52, 41, 48],
})
MEDALS_WINTER["Total"] = MEDALS_WINTER[["Gold","Silver","Bronze"]].sum(axis=1)

GENDER_DF = pd.DataFrame({
    "Year":     [1900,1908,1920,1932,1948,1960,1972,1984,1996,2004,2012,2016],
    "All":      [1.6, 1.8, 4.4, 9.0, 9.5, 18.0, 14.6, 23.0, 34.0, 40.7, 44.3, 45.0],
    "Summer":   [1.6, 1.8, 4.4, 9.0, 9.5, 18.0, 15.1, 23.0, 34.0, 40.7, 44.3, 45.0],
})
GENDER_WINTER = pd.DataFrame({
    "Year": [1924,1936,1948,1960,1972,1984,1994,2002,2010,2018],
    "Winter": [5.0, 12.0, 16.0, 22.0, 21.0, 31.0, 35.0, 38.0, 40.5, 43.0],
})

SPORTS_SUMMER = pd.DataFrame({
    "Sport":  ["Athletics","Swimming","Rowing","Gymnastics","Wrestling","Cycling","Shooting","Fencing"],
    "Gold":   [776, 692, 378, 344, 338, 312, 274, 248],
})
SPORTS_WINTER = pd.DataFrame({
    "Sport":  ["Cross-Country","Biathlon","Speed Skating","Alpine Skiing",
               "Ski Jumping","Ice Hockey","Luge","Bobsled"],
    "Gold":   [168, 140, 125, 112, 86, 78, 62, 55],
})

AGE_DF = pd.DataFrame({
    "Sport": ["Gymnastics","Swimming","Athletics","Weightlifting","Shooting","Sailing","Equestrian"],
    "AvgAge":[21.4, 22.6, 25.1, 26.3, 32.8, 34.5, 38.2],
})

KPI = {
    "All":    dict(tot=39783, gold=13372, silv=13116, broz=13295, nat=138),
    "Summer": dict(tot=33150, gold=11200, silv=10900, broz=11050, nat=130),
    "Winter": dict(tot=6633,  gold=2172,  silv=2216,  broz=2245,  nat=72),
}

def medal_df(season):
    if season == "Summer":
        return MEDALS_SUMMER
    if season == "Winter":
        return MEDALS_WINTER
    return MEDALS_ALL

def chart_opts():
    return dict(
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        font=dict(family="Inter, Helvetica, Arial, sans-serif", color=MUTED, size=12),
        margin=dict(l=10, r=10, t=45, b=10),
        height=380,
    )

def bar_top10(season, medal_type):
    df = medal_df(season).sort_values("Total", ascending=True).tail(10)
    col_map = {"All": "Total", "Gold": "Gold", "Silver": "Silver", "Bronze": "Bronze"}
    col = col_map[medal_type]

    colours = [
        GOLD if i == len(df)-1 else
        SILVER if i == len(df)-2 else
        BRONZE if i == len(df)-3 else
        "rgba(120,150,200,0.65)"
        for i in range(len(df))
    ]

    fig = go.Figure(go.Bar(
        x=df[col],
        y=df["Country"],
        orientation="h",
        marker_color=colours,
        text=df[col].apply(lambda v: f"{v:,}"),
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color=WHITE, size=11),
        hovertemplate="%{y}: <b>%{x:,}</b><extra></extra>",
    ))

    fig.update_layout(
        **chart_opts(),
        title=dict(text="Top 10 countries — medals", font=dict(size=14, color=NAVY)),
        xaxis=dict(showgrid=False, gridcolor=BORDER, zeroline=False, title="Medals"),
        yaxis=dict(showgrid=False, title="Country"),
    )
    return fig

def donut_medals(season, medal_type):
    k = KPI[season]
    vals = [k["gold"], k["silv"], k["broz"]]
    labs = ["Gold", "Silver", "Bronze"]
    cols = [GOLD, SILVER, BRONZE]

    if medal_type != "All":
        idx = {"Gold": 0, "Silver": 1, "Bronze": 2}[medal_type]
        vals = [v if i == idx else 0 for i, v in enumerate(vals)]

    fig = go.Figure(go.Pie(
        labels=labs,
        values=vals,
        hole=0.55,
        marker=dict(colors=cols),
        textinfo="percent",
        hovertemplate="%{label}: <b>%{value:,}</b><extra></extra>",
    ))

    fig.update_layout(
        **chart_opts(),
        title=dict(text="Medal type distribution", font=dict(size=14, color=NAVY)),
        legend=dict(orientation="h", x=0.1, y=-0.15, font=dict(size=11)),
    )
    return fig

def line_gender(season):
    if season == "Winter":
        df = GENDER_WINTER
        col = "Winter"
    else:
        df = GENDER_DF
        col = "Summer" if season == "Summer" else "All"

    fig = go.Figure(go.Scatter(
        x=df["Year"],
        y=df[col],
        mode="lines+markers",
        line=dict(color=ACCENT, width=2.5),
        marker=dict(color=ACCENT, size=6),
        fill="tozeroy",
        fillcolor="rgba(21,101,192,0.08)",
        hovertemplate="Year %{x}: <b>%{y:.1f}%</b><extra></extra>",
    ))

    fig.update_layout(
        **chart_opts(),
        title=dict(text="Female athlete participation (%)", font=dict(size=14, color=NAVY)),
        xaxis=dict(showgrid=False, title="Year"),
        yaxis=dict(showgrid=True, gridcolor=BORDER, range=[0, 55], ticksuffix="%", title="Percentage"),
    )
    return fig

def bar_sports(season):
    df = SPORTS_WINTER if season == "Winter" else SPORTS_SUMMER
    df = df.sort_values("Gold")

    fig = go.Figure(go.Bar(
        x=df["Gold"],
        y=df["Sport"],
        orientation="h",
        marker_color=GOLD,
        marker_line_width=0,
        text=df["Gold"],
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color=NAVY, size=10),
        hovertemplate="%{y}: <b>%{x}</b> golds<extra></extra>",
    ))

    fig.update_layout(
        **chart_opts(),
        title=dict(text="Top sports by gold medals", font=dict(size=14, color=NAVY)),
        xaxis=dict(showgrid=False, gridcolor=BORDER, title="Gold medals"),
        yaxis=dict(showgrid=False, title="Sport"),
    )
    return fig

def bar_age():
    df = AGE_DF.sort_values("AvgAge")
    colours = [GOLD if v < 25 else SILVER if v < 35 else BRONZE for v in df["AvgAge"]]

    fig = go.Figure(go.Bar(
        x=df["AvgAge"],
        y=df["Sport"],
        orientation="h",
        marker_color=colours,
        marker_line_width=0,
        text=df["AvgAge"].apply(lambda v: f"{v:.1f}"),
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color=WHITE, size=10),
        hovertemplate="%{y}: avg age <b>%{x:.1f}</b><extra></extra>",
    ))

    fig.update_layout(
        **chart_opts(),
        title=dict(text="Avg gold medalist age by sport", font=dict(size=14, color=NAVY)),
        xaxis=dict(showgrid=False, gridcolor=BORDER, range=[15, 45], title="Average age"),
        yaxis=dict(showgrid=False, title="Sport"),
    )
    return fig

# ── PAGE ────────────────────────────────────────────────────────
st.markdown(
    f"""
    <div style="background:{NAVY}; padding:18px 24px; border-left:6px solid {GOLD}; border-radius:10px;">
        <h1 style="color:white; margin:0; font-size:30px;">Olympic Games All-Time Dashboard</h1>
        <p style="color:rgba(255,255,255,0.7); margin:6px 0 0 0;">
            Athens 1896 – Rio 2016 · 271,116 athlete-events · Kaggle dataset
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

col1, col2 = st.columns(2)
with col1:
    season = st.selectbox("Season", ["All", "Summer", "Winter"], index=0)
with col2:
    medal_type = st.selectbox("Medal type", ["All", "Gold", "Silver", "Bronze"], index=0)

k = KPI[season]
if medal_type == "Gold":
    tot = k["gold"]
elif medal_type == "Silver":
    tot = k["silv"]
elif medal_type == "Bronze":
    tot = k["broz"]
else:
    tot = k["tot"]

gold_disp = f"{k['gold']:,}" if medal_type in ("All", "Gold") else "—"
silv_disp = f"{k['silv']:,}" if medal_type in ("All", "Silver") else "—"
broz_disp = f"{k['broz']:,}" if medal_type in ("All", "Bronze") else "—"

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total medals", f"{tot:,}")
k2.metric("Gold medals", gold_disp)
k3.metric("Silver medals", silv_disp)
k4.metric("Bronze medals", broz_disp)
k5.metric("Nations medalled", str(k["nat"]))

st.write("")


st.plotly_chart(bar_top10(season, medal_type), use_container_width=True)
#with r1c2:
   # st.plotly_chart(donut_medals(season, medal_type), use_container_width=True)

r2c1, r2c2, r2c3 = st.columns(3)
with r2c1:
    st.plotly_chart(bar_sports(season), use_container_width=True)
with r2c2:
    st.plotly_chart(bar_age(), use_container_width=True)
with r2c3:
    st.plotly_chart(line_gender(season), use_container_width=True)
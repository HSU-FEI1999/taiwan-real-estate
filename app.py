import pandas as pd
import plotly.express as px
import streamlit as st
from datetime import datetime

# =========================
# 頁面設定與視覺色票（依規格書）
# =========================
st.set_page_config(
    page_title="房市建案資料庫",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
    .main-title { color: #000000; font-weight: 700; font-size: 2rem; margin-bottom: 0.25rem; }
    .sub-title { color: #767171; font-size: 0.95rem; margin-bottom: 1rem; }
    .section-title { color: #000000; font-weight: 700; font-size: 1.2rem; margin-top: 1rem; margin-bottom: 0.5rem; }
    .highlight-val { color: #C55A11; font-weight: 700; }
    .price-red { color: #C00000; font-weight: 700; font-size: 1.35rem; }
    .year-badge {
        display: inline-block;
        background-color: #D90429;
        color: #FFFFFF;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        margin-left: 6px;
    }
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 8px;
    }
    .kpi-label { color: #767171; font-size: 0.82rem; margin-bottom: 4px; }
    .kpi-value { color: #C00000; font-weight: 700; font-size: 1.25rem; }
    .kpi-value-orange { color: #C55A11; font-weight: 700; font-size: 1.15rem; }
    .legend-dot {
        display: inline-block;
        width: 14px;
        height: 14px;
        border-radius: 50%;
        vertical-align: middle;
        margin-right: 4px;
    }
    .info-label { color: #000000; font-weight: 600; }
    .info-text { color: #767171; }
    a { color: #C55A11; font-weight: 600; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# 19 項標準建材配備欄位
MATERIAL_FIELDS = [
    "電子鎖",
    "氣密窗",
    "紗窗",
    "玻璃",
    "地坪",
    "隔音墊",
    "全戶淨水設備",
    "排水／防疫系統",
    "廚具三機",
    "廚具櫃體",
    "衛浴馬桶",
    "衛浴面盆",
    "衛浴鏡櫃",
    "衛浴下櫃",
    "衛浴五金",
    "衛浴暖風機",
    "新風機／全熱交換器",
    "空調室外機規劃",
    "制震器",
]


def default_materials():
    return pd.DataFrame(
        [
            {
                "項目": item,
                "品牌": "待確認",
                "型號": "待確認",
                "等級": "待確認",
                "資料來源": "待確認",
                "備註": "",
                "最後查核時間": "待確認",
            }
            for item in MATERIAL_FIELDS
        ]
    )


def init_sample_data():
    """建立明確標示為「範例資料」的測試建案，供功能預覽使用。"""
    if "projects" not in st.session_state:
        st.session_state["projects"] = [
            {
                "name": "範例建案 A（測試用資料）",
                "city": "新北市",
                "district": "板橋區",
                "address": "範例路一段 100 號",
                "status": "預售屋",
                "developer": "範例建設股份有限公司",
                "contractor": "範例營造股份有限公司",
                "architect": "範例聯合建築師事務所",
                "completion": "預計 117 年 6 月",
                "license_no": "待確認",
                "license_date": "待確認",
                "floors": "地上 15 層 / 地下 4 層",
                "total_units": 120,
                "retail_units": 4,
                "layout_plan": "2房（24~26坪）、3房（34~38坪）",
                "area_range": "24 ~ 38 坪",
                "land_area": "650 坪",
                "coverage_ratio": "待確認",
                "far": "待確認",
                "structure": "RC 鋼筋混凝土",
                "public_ratio": "33.5%",
                "parking_plan": "坡道平面 125 位",
                "parking_count": 125,
                "lat": 25.0265,
                "lon": 121.4680,
                "features": [
                    "本筆為系統預設範例資料，僅供介面與篩選功能測試。",
                    "您可至左側「管理後台」新增真實建案或上傳內政部實價登錄 CSV / Excel 檔案。",
                ],
                "updated_at": datetime.now().strftime("%Y-%m-%d"),
            }
        ]

    if "transactions" not in st.session_state:
        st.session_state["transactions"] = {
            "範例建案 A（測試用資料）": pd.DataFrame(
                [
                    {
                        "交易年月": "115年10月",
                        "樓層": "5",
                        "棟別": "A",
                        "戶別": "A1",
                        "格局": "2房",
                        "建物坪數": 25.2,
                        "車位坪數": 9.5,
                        "總價": 2050,
                        "車位總價": 230,
                        "單價": 72.2,
                        "備註": "範例資料",
                    },
                    {
                        "交易年月": "115年10月",
                        "樓層": "8",
                        "棟別": "A",
                        "戶別": "A2",
                        "格局": "3房",
                        "建物坪數": 36.4,
                        "車位坪數": 9.5,
                        "總價": 2920,
                        "車位總價": 240,
                        "單價": 73.6,
                        "備註": "範例資料",
                    },
                    {
                        "交易年月": "115年11月",
                        "樓層": "6",
                        "棟別": "B",
                        "戶別": "B1",
                        "格局": "2房",
                        "建物坪數": 24.8,
                        "車位坪數": 9.5,
                        "總價": 2060,
                        "車位總價": 230,
                        "單價": 73.8,
                        "備註": "範例資料",
                    },
                    {
                        "交易年月": "115年11月",
                        "樓層": "10",
                        "棟別": "A",
                        "戶別": "A2",
                        "格局": "3房",
                        "建物坪數": 36.4,
                        "車位坪數": 9.5,
                        "總價": 2995,
                        "車位總價": 245,
                        "單價": 75.5,
                        "備註": "範例資料",
                    },
                    {
                        "交易年月": "115年11月",
                        "樓層": "12",
                        "棟別": "B",
                        "戶別": "B3",
                        "格局": "3房",
                        "建物坪數": 35.0,
                        "車位坪數": 9.5,
                        "總價": 2940,
                        "車位總價": 240,
                        "單價": 77.1,
                        "備註": "範例資料",
                    },
                ]
            )
        }

    if "materials" not in st.session_state:
        st.session_state["materials"] = {
            "範例建案 A（測試用資料）": default_materials()
        }


def kpi_card(label: str, value: str, value_class: str = "kpi-value"):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="{value_class}">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_sales_table(df: pd.DataFrame):
    """套用規格書指定的銷況表底色與字色。"""
    def highlight_row(row):
        styles = [""] * len(row)
        layout_val = str(row.get("格局", ""))
        for idx, col in enumerate(df.columns):
            if col == "樓層":
                styles[idx] = "color: #595959; font-weight: 600;"
            elif col in ("戶別", "格局"):
                if "3房" in layout_val or "三房" in layout_val:
                    styles[idx] = "background-color: #C4DBF0; color: #000000; font-weight: 600;"
                elif "2房" in layout_val or "兩房" in layout_val:
                    styles[idx] = "background-color: #FBE5D6; color: #000000; font-weight: 600;"
            elif col == "單價":
                styles[idx] = "color: #C00000; font-weight: 700;"
        return styles

    return df.style.apply(highlight_row, axis=1)


def clean_uploaded_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """基礎實登清理：去除解約備註、去除完全重複列、標準化數值欄位。"""
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]

    # 若包含「備註」欄位，過濾解約資料
    if "備註" in df.columns:
        df["備註"] = df["備註"].fillna("").astype(str)
        df = df[~df["備註"].str.contains("解約|解除契約", na=False)]

    # 確保必要欄位存在
    required_cols = [
        "交易年月", "樓層", "棟別", "戶別", "格局",
        "建物坪數", "車位坪數", "總價", "車位總價", "單價", "備註",
    ]
    for col in required_cols:
        if col not in df.columns:
            df[col] = ""

    for num_col in ["建物坪數", "車位坪數", "總價", "車位總價", "單價"]:
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce")

    df = df.drop_duplicates()
    return df[required_cols].reset_index(drop=True)


def render_overview():
    st.markdown('<div class="main-title">房市建案資料庫</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">全台灣預售屋・新成屋・成屋｜整合實價登錄、銷況分析、格局統計與建材配備</div>',
        unsafe_allow_html=True,
    )

    projects = st.session_state["projects"]
    cities = ["全部"] + sorted(list({p["city"] for p in projects}))
    statuses = ["全部", "預售屋", "新成屋", "成屋"]

    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        kw = st.text_input("關鍵字搜尋（案名／行政區／路名／建商）", placeholder="例如：板橋、範例建案")
    with c2:
        sel_city = st.selectbox("縣市", cities)
    with c3:
        sel_status = st.selectbox("屋齡／類型", statuses)

    filtered = []
    for p in projects:
        if sel_city != "全部" and p["city"] != sel_city:
            continue
        if sel_status != "全部" and p["status"] != sel_status:
            continue
        if kw.strip():
            haystack = f"{p['name']} {p['city']} {p['district']} {p['address']} {p['developer']}"
            if kw.strip() not in haystack:
                continue
        filtered.append(p)

    st.markdown(f'<div class="section-title">搜尋結果（共 {len(filtered)} 筆）</div>', unsafe_allow_html=True)

    if not filtered:
        st.info("目前沒有符合條件的建案，請調整篩選條件或前往「管理後台」新增建案。")
        return

    for p in filtered:
        tx = st.session_state["transactions"].get(p["name"], pd.DataFrame())
        avg_unit = f"{tx['單價'].mean():.1f} 萬/坪" if not tx.empty and tx["單價"].notna().any() else "待匯入"
        tx_count = len(tx)
        with st.container(border=True):
            col_a, col_b, col_c, col_d = st.columns([3, 1.5, 1.5, 1])
            with col_a:
                st.markdown(f"**{p['name']}**　｜　{p['status']}")
                st.caption(f"{p['city']}{p['district']}・{p['address']}｜建商：{p['developer']}")
            with col_b:
                st.markdown(f'<span class="kpi-label">平均單價</span><br><span class="price-red">{avg_unit}</span>', unsafe_allow_html=True)
            with col_c:
                st.markdown(f'<span class="kpi-label">總戶數 / 實登筆數</span><br><span class="highlight-val">{p["total_units"]} 戶 / {tx_count} 筆</span>', unsafe_allow_html=True)
            with col_d:
                if st.button("查看建案", key=f"open_{p['name']}"):
                    st.session_state["selected_project"] = p["name"]
                    st.session_state["nav_mode"] = "建案詳細頁面"
                    st.rerun()


def render_project_detail():
    projects = st.session_state["projects"]
    names = [p["name"] for p in projects]
    default_name = st.session_state.get("selected_project", names[0])
    if default_name not in names:
        default_name = names[0]

    sel_name = st.selectbox("切換建案", names, index=names.index(default_name))
    st.session_state["selected_project"] = sel_name
    project = next(p for p in projects if p["name"] == sel_name)
    tx = st.session_state["transactions"].get(sel_name, pd.DataFrame())
    materials_df = st.session_state["materials"].get(sel_name, default_materials())

    # 頂部摘要區塊
    st.markdown(f'<div class="main-title">{project["name"]}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="sub-title">{project["city"]}{project["district"]}・{project["address"]}｜{project["status"]}｜{project["floors"]}</div>',
        unsafe_allow_html=True,
    )

    if not tx.empty and tx["單價"].notna().any():
        avg_u = f"{tx['單價'].mean():.1f} 萬/坪"
        range_u = f"{tx['單價'].min():.1f} ~ {tx['單價'].max():.1f} 萬/坪"
        avg_t = f"{tx['總價'].mean():.0f} 萬"
        range_t = f"{tx['總價'].min():.0f} ~ {tx['總價'].max():.0f} 萬"
    else:
        avg_u = range_u = avg_t = range_t = "待匯入"

    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        kpi_card("平均成交單價", avg_u)
    with k2:
        kpi_card("成交單價區間", range_u, "kpi-value-orange")
    with k3:
        kpi_card("平均成交總價", avg_t)
    with k4:
        kpi_card("成交總價區間", range_t, "kpi-value-orange")
    with k5:
        kpi_card("實登筆數 / 總戶數", f"{len(tx)} / {project['total_units']}", "kpi-value-orange")

    # 10 大分頁架構
    tabs = st.tabs([
        "1. 基本資料",
        "2. 建案位置與地圖",
        "3. 個案特色",
        "4. 建築外觀與公共空間",
        "5. 一樓配置圖",
        "6. 標準層／各樓層平面圖",
        "7. 實價登錄與銷況表",
        "8. 格局統計",
        "9. 建材配備",
        "10. 資料來源與更新時間",
    ])

    # Tab 1: 基本資料
    with tabs[0]:
        st.markdown('<div class="section-title">建案基本資料</div>', unsafe_allow_html=True)
        basic_rows = [
            ("案名", project["name"]),
            ("地址", f"{project['city']}{project['district']}{project['address']}"),
            ("行政區", f"{project['city']}{project['district']}"),
            ("建設公司", project["developer"]),
            ("營造公司", project["contractor"]),
            ("建築設計", project["architect"]),
            ("完工年月", project["completion"]),
            ("使用執照字號", project["license_no"]),
            ("使用執照核發日期", project["license_date"]),
            ("樓層規劃", project["floors"]),
            ("總戶數 / 店面戶數", f"{project['total_units']} 戶 / {project['retail_units']} 戶"),
            ("房型規劃", project["layout_plan"]),
            ("坪數規劃", project["area_range"]),
            ("基地面積", project["land_area"]),
            ("建蔽率 / 容積率", f"{project['coverage_ratio']} / {project['far']}"),
            ("結構型式", project["structure"]),
            ("公設比", project["public_ratio"]),
            ("車位規劃", project["parking_plan"]),
        ]
        st.dataframe(
            pd.DataFrame(basic_rows, columns=["欄位", "內容"]),
            use_container_width=True,
            hide_index=True,
        )
        st.caption("使用執照參考來源：[內政部國土管理署建築執照存根查詢系統](https://cloudbm.nlma.gov.tw/CPTL/)")

    # Tab 2: 建案位置與地圖
    with tabs[1]:
        st.markdown('<div class="section-title">建案位置與地圖</div>', unsafe_allow_html=True)
        map_df = pd.DataFrame([{"lat": project["lat"], "lon": project["lon"]}])
        st.map(map_df, zoom=15)
        st.caption("第一階段 MVP 先顯示精確座標點位；進階版可整合 Mapbox / Google Maps 繪製半透明基地多邊形與周邊機能圖層。")

    # Tab 3: 個案特色
    with tabs[2]:
        st.markdown('<div class="section-title">個案特色</div>', unsafe_allow_html=True)
        for feat in project.get("features", []):
            st.markdown(f"- {feat}")

    # Tab 4: 建築外觀與公共空間
    with tabs[3]:
        st.markdown('<div class="section-title">建築外觀與公共空間</div>', unsafe_allow_html=True)
        img_files = st.file_uploader("上傳已授權的建案外觀或公設圖片", type=["png", "jpg", "jpeg"], accept_multiple_files=True, key="gallery_upload")
        if img_files:
            cols = st.columns(min(len(img_files), 3))
            for idx, f in enumerate(img_files):
                with cols[idx % 3]:
                    st.image(f, caption=f"{f.name}（請確認來源與授權）", use_container_width=True)
        else:
            st.info("尚未上傳圖片。刊登前請確認圖片來自建商官網、已授權資料或自行拍攝，切勿直接使用未授權網路圖片。")

    # Tab 5: 一樓配置圖
    with tabs[4]:
        st.markdown('<div class="section-title">一樓配置圖</div>', unsafe_allow_html=True)
        g_file = st.file_uploader("上傳合法取得之一樓配置圖", type=["png", "jpg", "jpeg"], key="gf_upload")
        if g_file:
            st.image(g_file, caption="一樓配置圖預覽（請於備註標示來源與版權）", use_container_width=True)
        st.markdown(
            "建議標示項目：道路名稱與寬度、車道出入口、社區人行入口、大廳位置、店面位置、中庭／花園／卸貨區與北向指南針。"
        )

    # Tab 6: 標準層／各樓層平面圖
    with tabs[5]:
        st.markdown('<div class="section-title">標準層／各樓層平面圖</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <span class="legend-dot" style="background:#2E75B6;"></span> **三房戶別標記色（#2E75B6）**　　
            <span class="legend-dot" style="background:#C55A11;"></span> **兩房戶別標記色（#C55A11）**
            """,
            unsafe_allow_html=True,
        )
        p_file = st.file_uploader("上傳標準層／各樓層平面圖", type=["png", "jpg", "jpeg"], key="plan_upload")
        if p_file:
            st.image(p_file, caption="平面圖預覽（第二階段可擴充拖拉 1.19cm 圓形戶別標記與匯出 PDF）", use_container_width=True)

    # Tab 7: 實價登錄與銷況表
    with tabs[6]:
        st.markdown(
            '<div class="section-title">實價登錄與銷況表 <span class="year-badge">當年度篩選</span></div>',
            unsafe_allow_html=True,
        )

        if tx.empty:
            st.info("此建案尚無實價登錄資料，請前往左側「管理後台」匯入 CSV / Excel。")
        else:
            # 篩選條件
            fc1, fc2, fc3, fc4 = st.columns(4)
            with fc1:
                ym_opts = ["全部"] + sorted(tx["交易年月"].dropna().astype(str).unique().tolist())
                sel_ym = st.selectbox("指定年月（例如：115年11月）", ym_opts)
            with fc2:
                floor_opts = ["全部"] + sorted(tx["樓層"].dropna().astype(str).unique().tolist())
                sel_floor = st.selectbox("指定樓層", floor_opts)
            with fc3:
                unit_opts = ["全部"] + sorted(tx["戶別"].dropna().astype(str).unique().tolist())
                sel_unit = st.selectbox("指定戶別", unit_opts)
            with fc4:
                layout_opts = ["全部"] + sorted(tx["格局"].dropna().astype(str).unique().tolist())
                sel_layout = st.selectbox("指定房型", layout_opts)

            sort_by = st.radio(
                "排序方式",
                ["年月＋單價", "年月＋總價", "單價高到低", "單價低到高"],
                horizontal=True,
            )

            fdf = tx.copy()
            if sel_ym != "全部":
                fdf = fdf[fdf["交易年月"].astype(str) == sel_ym]
            if sel_floor != "全部":
                fdf = fdf[fdf["樓層"].astype(str) == sel_floor]
            if sel_unit != "全部":
                fdf = fdf[fdf["戶別"].astype(str) == sel_unit]
            if sel_layout != "全部":
                fdf = fdf[fdf["格局"].astype(str) == sel_layout]

            if sort_by == "單價高到低":
                fdf = fdf.sort_values("單價", ascending=False)
            elif sort_by == "單價低到高":
                fdf = fdf.sort_values("單價", ascending=True)
            elif sort_by == "年月＋總價":
                fdf = fdf.sort_values(["交易年月", "總價"], ascending=[False, False])
            else:
                fdf = fdf.sort_values(["交易年月", "單價"], ascending=[False, False])

            # 篩選結果摘要 KPI
            m1, m2, m3, m4 = st.columns(4)
            with m1:
                kpi_card("篩選平均單價", f"{fdf['單價'].mean():.1f} 萬/坪" if not fdf.empty and fdf["單價"].notna().any() else "-")
            with m2:
                kpi_card("篩選平均總價", f"{fdf['總價'].mean():.0f} 萬" if not fdf.empty and fdf["總價"].notna().any() else "-")
            with m3:
                kpi_card("篩選平均車位價", f"{fdf['車位總價'].mean():.0f} 萬" if not fdf.empty and fdf["車位總價"].notna().any() else "-")
            with m4:
                kpi_card("篩選筆數", f"{len(fdf)} 筆", "kpi-value-orange")

            st.dataframe(style_sales_table(fdf), use_container_width=True, hide_index=True)

            # 圖表區
            ch1, ch2 = st.columns(2)
            with ch1:
                trend = fdf.groupby("交易年月", as_index=False)["單價"].mean()
                fig_line = px.line(trend, x="交易年月", y="單價", markers=True, title="成交單價折線圖（萬／坪）", color_discrete_sequence=["#C00000"])
                st.plotly_chart(fig_line, use_container_width=True)
            with ch2:
                vol = fdf.groupby("交易年月", as_index=False).size().rename(columns={"size": "筆數"})
                fig_bar = px.bar(vol, x="交易年月", y="筆數", title="每月成交筆數長條圖", color_discrete_sequence=["#C55A11"])
                st.plotly_chart(fig_bar, use_container_width=True)

            ch3, ch4 = st.columns(2)
            with ch3:
                floor_cmp = fdf.groupby("樓層", as_index=False)["單價"].mean()
                fig_floor = px.bar(floor_cmp, x="樓層", y="單價", title="各樓層成交單價比較", color_discrete_sequence=["#2E75B6"])
                st.plotly_chart(fig_floor, use_container_width=True)
            with ch4:
                layout_cmp = fdf.groupby("格局", as_index=False)["單價"].mean()
                fig_layout = px.bar(layout_cmp, x="格局", y="單價", title="各房型成交均價比較", color_discrete_sequence=["#C4DBF0"])
                st.plotly_chart(fig_layout, use_container_width=True)

    # Tab 8: 格局統計
    with tabs[7]:
        st.markdown('<div class="section-title">格局統計</div>', unsafe_allow_html=True)
        if tx.empty:
            st.info("匯入實價登錄資料後，系統會自動計算各房型筆數、占比與均價。")
        else:
            stats = (
                tx.groupby("格局", as_index=False)
                .agg(
                    成交筆數=("格局", "count"),
                    平均建物坪數=("建物坪數", "mean"),
                    平均單價=("單價", "mean"),
                    平均總價=("總價", "mean"),
                )
            )
            stats["占比 (%)"] = (stats["成交筆數"] / stats["成交筆數"].sum() * 100).round(1)
            stats["平均建物坪數"] = stats["平均建物坪數"].round(2)
            stats["平均單價"] = stats["平均單價"].round(1)
            stats["平均總價"] = stats["平均總價"].round(0)

            st.dataframe(stats, use_container_width=True, hide_index=True)

            pc1, pc2 = st.columns(2)
            with pc1:
                fig_pie = px.pie(
                    stats,
                    names="格局",
                    values="成交筆數",
                    title="各房型成交占比",
                    color_discrete_sequence=["#C55A11", "#2E75B6", "#C4DBF0", "#FBE5D6"],
                )
                st.plotly_chart(fig_pie, use_container_width=True)
            with pc2:
                fig_lbar = px.bar(
                    stats,
                    x="格局",
                    y="平均總價",
                    title="各房型平均總價（萬元）",
                    color_discrete_sequence=["#C00000"],
                )
                st.plotly_chart(fig_lbar, use_container_width=True)

    # Tab 9: 建材配備
    with tabs[8]:
        st.markdown('<div class="section-title">建材配備（19 項標準欄位）</div>', unsafe_allow_html=True)
        st.caption("尚未取得資料的項目預設顯示「待確認」，不自行推測。可直接於下方表格編輯並儲存。")
        edited_mat = st.data_editor(
            materials_df,
            use_container_width=True,
            hide_index=True,
            num_rows="fixed",
            key=f"mat_editor_{sel_name}",
        )
        if st.button("儲存建材配備變更", key=f"save_mat_{sel_name}"):
            st.session_state["materials"][sel_name] = edited_mat
            st.success("已更新目前連線中的建材配備資料！")

    # Tab 10: 資料來源與更新時間
    with tabs[9]:
        st.markdown('<div class="section-title">資料來源與更新時間</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            - **最後更新時間**：{project.get('updated_at', '待確認')}
            - **實價登錄主要來源**：[內政部不動產交易實價查詢服務網](https://lvr.land.moi.gov.tw)
            - **使用執照主要來源**：[內政部國土管理署建築執照存根查詢系統](https://cloudbm.nlma.gov.tw/CPTL/)
            - **交叉比對參考**：[591 房屋交易網](https://www.591.com.tw)、[每日實登](https://dualtaipei.datazen.info)
            - **免責聲明**：本平台整理之實價登錄與公開資料僅供市場研究參考，不作為保證成交價格、投資報酬或購屋承諾。
            """
        )


def render_admin():
    st.markdown('<div class="main-title">管理後台（MVP）</div>', unsafe_allow_html=True)
    st.info("提醒：第一階段 Streamlit 尚未串接雲端資料庫（如 Supabase），在此新增的建案與上傳的實登資料僅保留於本次瀏覽階段，重新整理網頁會重置。請勿將個資或機密銷控表上傳至公開 GitHub。")

    tab_add, tab_import = st.tabs(["新增建案資料", "匯入實價登錄 CSV／Excel"])

    with tab_add:
        with st.form("add_project_form"):
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("建案名稱 *", placeholder="例如：OO 苑")
                city = st.text_input("縣市", value="新北市")
                district = st.text_input("行政區", value="板橋區")
                address = st.text_input("地址", placeholder="路名與門牌")
                status = st.selectbox("類型", ["預售屋", "新成屋", "成屋"])
                developer = st.text_input("建設公司", value="待確認")
                contractor = st.text_input("營造公司", value="待確認")
            with c2:
                architect = st.text_input("建築設計", value="待確認")
                completion = st.text_input("完工年月", value="待確認")
                floors = st.text_input("樓層規劃", value="地上 15 層 / 地下 4 層")
                total_units = st.number_input("總戶數", min_value=1, value=100)
                retail_units = st.number_input("店面戶數", min_value=0, value=0)
                lat = st.number_input("緯度 (lat)", value=25.0265, format="%.6f")
                lon = st.number_input("經度 (lon)", value=121.4680, format="%.6f")

            submitted = st.form_submit_button("新增建案")
            if submitted:
                if not name.strip():
                    st.error("請輸入建案名稱。")
                else:
                    new_p = {
                        "name": name.strip(),
                        "city": city.strip(),
                        "district": district.strip(),
                        "address": address.strip() or "待確認",
                        "status": status,
                        "developer": developer.strip() or "待確認",
                        "contractor": contractor.strip() or "待確認",
                        "architect": architect.strip() or "待確認",
                        "completion": completion.strip() or "待確認",
                        "license_no": "待確認",
                        "license_date": "待確認",
                        "floors": floors.strip(),
                        "total_units": int(total_units),
                        "retail_units": int(retail_units),
                        "layout_plan": "待確認",
                        "area_range": "待確認",
                        "land_area": "待確認",
                        "coverage_ratio": "待確認",
                        "far": "待確認",
                        "structure": "待確認",
                        "public_ratio": "待確認",
                        "parking_plan": "待確認",
                        "parking_count": 0,
                        "lat": float(lat),
                        "lon": float(lon),
                        "features": ["尚未填寫個案特色。"],
                        "updated_at": datetime.now().strftime("%Y-%m-%d"),
                    }
                    st.session_state["projects"].append(new_p)
                    st.session_state["transactions"][new_p["name"]] = pd.DataFrame()
                    st.session_state["materials"][new_p["name"]] = default_materials()
                    st.success(f"已新增建案：{new_p['name']}！可切換到「建案詳細頁面」查看。")

    with tab_import:
        target_names = [p["name"] for p in st.session_state["projects"]]
        target_project = st.selectbox("選擇要匯入的建案", target_names)
        uploaded = st.file_uploader("上傳實價登錄 CSV 或 Excel 檔案", type=["csv", "xlsx"])
        st.caption("建議欄位名稱：交易年月、樓層、棟別、戶別、格局、建物坪數、車位坪數、總價、車位總價、單價、備註")

        if uploaded is not None:
            raw_df = (
                pd.read_csv(uploaded)
                if uploaded.name.lower().endswith(".csv")
                else pd.read_excel(uploaded)
            )
            cleaned = clean_uploaded_transactions(raw_df)
            st.write(f"清理後筆數：{len(cleaned)} 筆（已自動排除含「解約」備註及重複資料）")
            st.dataframe(cleaned.head(20), use_container_width=True, hide_index=True)

            if st.button("確認匯入此建案"):
                st.session_state["transactions"][target_project] = cleaned
                st.success(f"已成功匯入 {len(cleaned)} 筆資料至「{target_project}」！")


def main():
    init_sample_data()
    if "nav_mode" not in st.session_state:
        st.session_state["nav_mode"] = "建案搜尋與總覽"

    with st.sidebar:
        st.markdown("### 房市建案資料庫")
        mode = st.radio(
            "功能選單",
            ["建案搜尋與總覽", "建案詳細頁面", "管理後台"],
            index=["建案搜尋與總覽", "建案詳細頁面", "管理後台"].index(st.session_state["nav_mode"]),
        )
        st.session_state["nav_mode"] = mode

    if mode == "建案搜尋與總覽":
        render_overview()
    elif mode == "建案詳細頁面":
        render_project_detail()
    else:
        render_admin()


if __name__ == "__main__":
    main()
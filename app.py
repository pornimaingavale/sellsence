# import streamlit as st
# import pandas as pd
# import joblib
# import plotly.express as px
# import plotly.graph_objects as go
# import os
# import numpy as np
# import time
# from sklearn.cluster import KMeans
# from sklearn.preprocessing import StandardScaler, OneHotEncoder
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# import json
# import base64
# from io import BytesIO
# from collections import Counter, defaultdict
# import streamlit.components.v1 as components
# from groq import Groq

# # Create a single Groq client (reused across requests)
# # Ensure you have set the environment variable GROQ_API_KEY
# groq_client = Groq(
#     api_key=os.environ.get("GROQ_API_KEY")
# )

# def ask_groq_chat(messages, model="llama-3.3-70b-versatile"):
#     """
#     messages: list of {"role": "system"|"user"|"assistant", "content": str}
#     returns: assistant reply string
#     """
#     chat_completion = groq_client.chat.completions.create(
#         model=model,
#         messages=messages,
#         temperature=0.2,
#         max_tokens=512,
#     )
#     return chat_completion.choices[0].message.content

# # ---------------------------
# # 🌌 Neon Cyberpunk Global UI
# # ---------------------------
# neon_css = r"""
# <style>
# :root{
#   --neon-1: #00ffe1;
#   --neon-2: #9d00ff;
#   --bg: #050008;
# }
# html, body, [data-testid="stAppViewContainer"] {
#   background: var(--bg) !important;
#   color: #e6f7ff;
# }
# .video-bg {
#   position: fixed;
#   top: 0;
#   left: 0;
#   width: 100%;
#   height: 100%;
#   z-index: -2;
#   overflow: hidden;
# }
# .video-bg video {
#   min-width: 100%;
#   min-height: 100%;
#   width: auto;
#   height: auto;
#   position: absolute;
#   top: 50%;
#   left: 50%;
#   transform: translate(-50%, -50%);
#   filter: saturate(1.1) contrast(1.03) brightness(0.55);
# }
# .block-container {
#   background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.02));
#   border-radius: 16px;
#   padding: 20px;
#   border: 1px solid rgba(157,0,255,0.12);
#   box-shadow: 0 6px 40px rgba(157,0,255,0.08);
# }
# h1, h2, h3 { font-weight: 900; color: white; letter-spacing: 1px;}
# .neon {
#   font-size: 36px;
#   font-weight: 900;
#   color: white;
#   text-transform: uppercase;
#   text-shadow: 0 0 8px rgba(0,255,225,0.55), 0 0 24px rgba(157,0,255,0.18);
# }
# .kpi {
#   background: linear-gradient(135deg, rgba(0,255,225,0.06), rgba(157,0,255,0.04));
#   border-radius: 12px;
#   padding: 16px;
#   border: 1px solid rgba(0,255,225,0.08);
# }
# .stButton>button{
#   background: linear-gradient(90deg,var(--neon-1),var(--neon-2));
#   color: black;
#   font-weight: 800;
#   border-radius: 12px;
# }
# .small-muted{ color: rgba(230,247,255,0.7); font-size:13px }
# </style>
# """

# st.set_page_config(page_title="SellSense — Neon", layout="wide")
# st.markdown(neon_css, unsafe_allow_html=True)

# # ---------------------------
# # Dynamic Model Path
# # ---------------------------
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# MODEL_PATH = os.path.join(BASE_DIR, "models", "blackfriday_sell_model_subset.pkl")
# REPORTS_FOLDER = os.path.join(BASE_DIR, "reports")

# # ---------------------------
# # Landing / Welcome
# # ---------------------------
# if "welcome_done" not in st.session_state:
#     st.session_state.welcome_done = False

# if not st.session_state.welcome_done:
#     video_path = os.path.join(BASE_DIR, "assets", "marketing.mp4")
#     if os.path.exists(video_path):
#         video_b64 = base64.b64encode(open(video_path, "rb").read()).decode()
#         video_html = f"""
#         <div class='video-bg'>
#           <video autoplay muted loop playsinline>
#             <source src='data:video/mp4;base64,{video_b64}' type='video/mp4'>
#           </video>
#         </div>
#         """
#         st.markdown(video_html, unsafe_allow_html=True)
#     else:
#         st.markdown("<div class='video-bg'></div>", unsafe_allow_html=True)

#     st.markdown('<div class="block-container">', unsafe_allow_html=True)
#     st.markdown('<div style="display:flex;align-items:center;justify-content:space-between">', unsafe_allow_html=True)
#     st.markdown('<div><h1 class="neon">⚡ SellSense</h1><h3 class="small-muted">AI powered sales forecasting & retail intelligence</h3></div>', unsafe_allow_html=True)
#     st.markdown('<div style="text-align:right">', unsafe_allow_html=True)
#     if st.button("🚀 Enter Dashboard"):
#         st.session_state.welcome_done = True
#     st.markdown('</div>', unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)
#     st.stop()

# # ---------------------------
# # Sidebar & Navigation (moved to `sidebar.py`)
# # ---------------------------
# try:
#     import importlib.util

#     sidebar_path = os.path.join(os.path.dirname(__file__), "sidebar.py")
#     spec = importlib.util.spec_from_file_location("sellsense_sidebar", sidebar_path)
#     sidebar_mod = importlib.util.module_from_spec(spec)
#     spec.loader.exec_module(sidebar_mod)
#     page, uploaded_file = sidebar_mod.render_sidebar()
# except Exception as e:
#     st.warning(f"Failed to load sidebar module: {e}")
#     # Fallback to inline sidebar if dynamic import fails
#     st.sidebar.title("🛍 SellSense Control Panel")
#     st.sidebar.markdown("Neon UI • AI features")
#     st.sidebar.caption("Developed by: Porni Ingavale")
#     page = st.sidebar.radio("Navigation", ["Dashboard", "Advanced Charts", "Customer Insights", "Business Intelligence", "Chatbot AI", "Reports"], index=0)
#     uploaded_file = st.file_uploader("📂 Upload Sales CSV", type=["csv"])


# # ---------------------------
# # Helper Functions
# # ---------------------------
# def upgrade_chart(fig):
#     try:
#         fig.update_layout(
#             template="plotly_dark",
#             autosize=True,
#             hovermode="x unified",
#             transition_duration=600,
#             paper_bgcolor="rgba(0,0,0,0)",
#             plot_bgcolor="rgba(0,0,0,0)",
#             title_font_size=18,
#             margin=dict(l=10, r=10, t=40, b=20)
#         )
#         for trace in fig.data:
#             if hasattr(trace, 'marker') and trace.marker is not None:
#                 try:
#                     trace.marker.update(line=dict(width=0.5))
#                 except Exception:
#                     pass
#             if getattr(trace, 'type', None) == 'bar':
#                 try:
#                     trace.update(marker_line_width=0.5)
#                 except Exception:
#                     pass
#     except Exception:
#         pass
#     return fig

# def kpi_count(id_name, value, prefix="", suffix=""):
#     html = f"""
# <div id='{id_name}' style='font-size:28px;font-weight:900'></div>
# <script>
# const el = document.getElementById('{id_name}');
# const end = {float(value):.2f};
# const prefix = '{prefix}';
# const suffix = '{suffix}';
# let start = 0;
# const duration = 900;
# const stepTime = Math.abs(Math.floor(duration / 60));
# let steps = Math.ceil(duration / stepTime);
# let increment = (end - start) / steps;
# let current = start;
# let i = 0;
# const timer = setInterval(()=>{{
#   current += increment;
#   i += 1;
#   if(i>=steps){{ current = end; clearInterval(timer); }}
#   el.innerText = prefix + Number(current.toFixed(0)).toLocaleString() + suffix;
# }}, stepTime);
# </script>
# """
#     components.html(html, height=50)


# # ---------------------------
# # Main App Logic
# # ---------------------------
# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
#     st.success("✔ File uploaded successfully!")

#     # Load model and predict
#     if os.path.exists(MODEL_PATH):
#         try:
#             model = joblib.load(MODEL_PATH)
#             preds = model.predict(df)
#             df["Predicted_Sales"] = preds
#         except Exception as e:
#             st.warning("Model load/predict failed: " + str(e))
#             df["Predicted_Sales"] = np.nan
#     else:
#         st.warning("Model not found. Predictions will be skipped.")
#         df["Predicted_Sales"] = np.nan

#     # Safe defaults
#     if "Product_ID" not in df.columns:
#         df["Product_ID"] = "P_UNKNOWN"
#     if "User_ID" not in df.columns:
#         df["User_ID"] = np.arange(len(df)).astype(str)

#     # ========== DASHBOARD ==========
#     if page == "Dashboard":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.markdown('<div style="display:flex;justify-content:space-between;align-items:center">', unsafe_allow_html=True)
#         st.markdown('<h2 class="neon">📊 Dashboard</h2>', unsafe_allow_html=True)
#         st.markdown('<div class="small-muted">Neon cyberpunk UI • Interactive KPIs</div>', unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#         with st.expander("📌 Preview of Prediction Results (first 10 rows)"):
#             st.dataframe(df.head(10), use_container_width=True)

#         # KPIs
#         avg_sales = float(df["Predicted_Sales"].mean(skipna=True)) if df["Predicted_Sales"].notna().any() else 0
#         total_sales = float(df["Predicted_Sales"].sum(skipna=True)) if df["Predicted_Sales"].notna().any() else 0
#         product_sales_sum = df.groupby("Product_ID")["Predicted_Sales"].sum().fillna(0)
#         best_product = product_sales_sum.idxmax() if not product_sales_sum.empty else "-"

#         k1, k2, k3 = st.columns([1.2,1.2,1])
#         with k1:
#             st.write("💰 Average Predicted Sale")
#             st.write(f"₹ {avg_sales:,.0f}")
#         with k2:
#             st.write("📌 Total Predicted Sales")
#             st.write(f"₹ {total_sales:,.0f}")
#         with k3:
#             st.write("🏆 Best Performing Product")
#             st.write(best_product)

#         # Sparkline
#         try:
#             spark_vals = df["Predicted_Sales"].fillna(method="ffill").head(60).values
#             if len(spark_vals) > 3:
#                 spark_df = pd.DataFrame({"idx": list(range(len(spark_vals))), "sales": spark_vals})
#                 fig_spark = px.area(spark_df, x="idx", y="sales", height=120, title="Recent Prediction Trend")
#                 st.plotly_chart(upgrade_chart(fig_spark), use_container_width=True)
#         except Exception:
#             pass

#         st.markdown("---")

#         # Top products
#         st.subheader("📈 Top 10 Products by Predicted Sales")
#         top_prod = product_sales_sum.sort_values(ascending=False).head(10)
#         st.plotly_chart(upgrade_chart(px.bar(x=top_prod.index, y=top_prod.values, labels={'x':'Product','y':'Sales'})), use_container_width=True)

#         # Distribution
#         st.subheader("📊 Predicted Sales Distribution")
#         fig_hist = px.histogram(df, x="Predicted_Sales", nbins=40, title="Predicted Sales Distribution")
#         st.plotly_chart(upgrade_chart(fig_hist), use_container_width=True)

#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== ADVANCED CHARTS ==========
#     elif page == "Advanced Charts":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.header("📊 Advanced Visualizations")
#         cols = st.columns(2)
#         if "Product_Category_1" in df.columns and "Gender" in df.columns:
#             pivot = df.pivot_table(values="Predicted_Sales", index="Product_Category_1", columns="Gender", aggfunc="mean")
#             fig_heat = px.imshow(pivot, text_auto=True, title="Category vs Gender Heatmap")
#             st.plotly_chart(upgrade_chart(fig_heat), use_container_width=True)
#         with cols[0]:
#             if "Age" in df.columns:
#                 fig_box = px.box(df, x="Age", y="Predicted_Sales", title="Spending by Age")
#                 st.plotly_chart(upgrade_chart(fig_box), use_container_width=True)
#         with cols[1]:
#             if "Occupation" in df.columns:
#                 occ = df.groupby("Occupation")["Predicted_Sales"].mean().sort_values()
#                 fig_area = px.area(occ, title="Occupation-wise Spending")
#                 st.plotly_chart(upgrade_chart(fig_area), use_container_width=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== CUSTOMER INSIGHTS ==========
#     elif page == "Customer Insights":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.header("🧠 Customer Behavior Insights")
#         if "Gender" in df.columns:
#             g = df.groupby("Gender")["Predicted_Sales"].mean()
#             st.info(f"🔍 Highest spending gender: **{g.idxmax()}**")
#         if "Age" in df.columns:
#             age_spend = df.groupby("Age")["Predicted_Sales"].mean()
#             fig_pie = px.pie(values=age_spend.values, names=age_spend.index, title="Which Age Group Buys the Most?")
#             st.plotly_chart(upgrade_chart(fig_pie), use_container_width=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== BUSINESS INTELLIGENCE ==========
#     elif page == "Business Intelligence":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.header("💡 Business Intelligence — Personas & Recommendations")

#         # Customer Persona Generator
#         st.subheader("🧩 Customer Persona Generator (KMeans)")
#         with st.spinner("Generating personas..."):
#             features = []
#             cat_cols = []
#             if "Age" in df.columns:
#                 features.append("Age")
#             if "Gender" in df.columns:
#                 cat_cols.append("Gender")
#             if "City_Category" in df.columns:
#                 cat_cols.append("City_Category")
#             if "Occupation" in df.columns:
#                 cat_cols.append("Occupation")
#             if "Product_Category_1" in df.columns:
#                 features.append("Product_Category_1")

#             prep_cols = features + cat_cols
#             if len(prep_cols) > 0:
#                 try:
#                     df_persona = df[prep_cols].copy()
#                     df_persona = df_persona.fillna(df_persona.median(numeric_only=True)).fillna("Unknown")
#                     numeric_feats = [c for c in df_persona.columns if df_persona[c].dtype in ("int64", "float64")]
#                     cat_feats = [c for c in df_persona.columns if c not in numeric_feats]

#                     transformers = []
#                     if numeric_feats:
#                         transformers.append(("num", StandardScaler(), numeric_feats))
#                     if cat_feats:
#                         transformers.append(("cat", OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_feats))

#                     if transformers:
#                         ct = ColumnTransformer(transformers)
#                         X = ct.fit_transform(df_persona)
#                         k = st.slider("Select number of personas (k)", 2, 6, 3)
#                         km = KMeans(n_clusters=k, random_state=42)
#                         clusters = km.fit_predict(X)
#                         df["persona_cluster"] = clusters

#                         personas = []
#                         for c in range(k):
#                             group = df[df["persona_cluster"] == c]
#                             summary = {"Persona ID": int(c), "Members": len(group)}
#                             for col in cat_cols:
#                                 try:
#                                     summary[col] = group[col].mode().iloc[0]
#                                 except:
#                                     summary[col] = "-"
#                             for col in numeric_feats:
#                                 summary[col + "_mean"] = round(group[col].mean(), 2)
#                             personas.append(summary)

#                         st.success("🎉 Personas generated successfully!")
#                         st.table(pd.DataFrame(personas))
#                 except Exception as e:
#                     st.error("Persona generation failed: " + str(e))
#             else:
#                 st.warning("⚠ No usable columns found for persona creation.")

#         st.markdown("---")

#         # Product Recommendation Engine
#         st.subheader("🛒 Product Recommendation Engine")
#         with st.spinner("Building recommendation model..."):
#             try:
#                 basket = df.groupby('User_ID')['Product_ID'].apply(lambda x: list(x))
#                 cooccur = defaultdict(Counter)
#                 for prods in basket:
#                     unique = list(set(prods))
#                     for i in range(len(unique)):
#                         for j in range(i+1, len(unique)):
#                             a, b = unique[i], unique[j]
#                             cooccur[a][b] += 1
#                             cooccur[b][a] += 1

#                 prod_select = st.selectbox('Select a product to get recommendations', sorted(df['Product_ID'].unique()))
#                 if prod_select:
#                     recommendations = [p for p, cnt in cooccur.get(prod_select, {}).most_common(10)]
#                     if recommendations:
#                         st.write(f"Products often bought with **{prod_select}**:")
#                         st.write(recommendations[:5])
#                     else:
#                         st.info("No co-purchase data available for this product.")

#                  # Example
#                     product_sales_sum = df.groupby("Product_ID")["Predicted_Sales"].sum()

#                 st.markdown("**Top 5 Products to promote (predicted sales):**")

#                 try:
#                     # Make sure top_products is defined first
#                     # Example: calculate top 5 products from your DataFrame df
#                     top_products = df.groupby('Product_ID')['Predicted_Sales'].sum().sort_values(ascending=False).head(5)

#                     # Convert to DataFrame with proper column names for display
#                     top_products = top_products.reset_index().rename(columns={'Predicted_Sales':'Predicted_sales_sum'})

#                     # Display in Streamlit
#                     st.table(top_products)

#                 except Exception as e:
#                     st.error(f"Failed to generate top products: {e}")

#             except Exception as e:
#                 st.error("Recommendation engine failed: " + str(e))

#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== CHATBOT AI (GROQ LLAMA 3) ==========
#     elif page == "Chatbot AI":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.header("🤖 Chatbot AI (Groq Llama 3)")

#         # Keep chat history in session
#         if "chat_history" not in st.session_state:
#             st.session_state.chat_history = [
#                 {
#                     "role": "assistant",
#                     "content": "Hi! I am your SellSense Llama 3 assistant. Ask me anything about your sales data, predictions, or strategy.",
#                 }
#             ]

#         # Build a small data summary to make the assistant data-aware
#         data_context = ""
#         if "Predicted_Sales" in df.columns and df["Predicted_Sales"].notna().any():
#             try:
#                 total_sales = float(df["Predicted_Sales"].sum())
#                 avg_sales = float(df["Predicted_Sales"].mean())
#                 best_product = (
#                     df.groupby("Product_ID")["Predicted_Sales"].sum().idxmax()
#                     if "Product_ID" in df.columns
#                     else "Unknown"
#                 )

#                 data_context = (
#                     f"Total predicted sales: {total_sales:.0f}. "
#                     f"Average predicted sale per row: {avg_sales:.0f}. "
#                     f"Best performing product by predicted sales: {best_product}."
#                 )
#             except Exception:
#                 data_context = ""

#         # Show existing conversation
#         for msg in st.session_state.chat_history:
#             if msg["role"] == "user":
#                 st.markdown(f"**You:** {msg['content']}")
#             else:
#                 st.markdown(f"**AI:** {msg['content']}")

#         # New user input
#         user_query = st.text_input(
#             "Ask the SellSense AI anything about your data or business:",
#             key="chatbot_ai_input",
#         )

#         if st.button("Send", key="chatbot_ai_send") and user_query.strip():
#             system_prompt = (
#                 "You are SellSense, an AI sales analyst for retail data. "
#                 "Use the provided data context when helpful, and explain answers clearly."
#             )

#             # Enrich user message with current data summary
#             if data_context:
#                 user_content = (
#                     f"User question: {user_query}\n\n"
#                     f"Current data summary:\n{data_context}"
#                 )
#             else:
#                 user_content = user_query

#             messages = [
#                 {"role": "system", "content": system_prompt},
#             ] + st.session_state.chat_history + [
#                 {"role": "user", "content": user_content},
#             ]

#             # Call Groq Llama 3 chat completion
#             try:
#                 ai_reply = ask_groq_chat(messages)
#             except Exception as e:
#                 ai_reply = f"Error while contacting Groq API: {e}"

#             # Update history and rerun
#             st.session_state.chat_history.append(
#                 {"role": "user", "content": user_query}
#             )
#             st.session_state.chat_history.append(
#                 {"role": "assistant", "content": ai_reply}
#             )

#             # Streamlit renamed `experimental_rerun` to `rerun` in newer versions.
#             # Use `rerun` if available, otherwise fall back to `experimental_rerun`.
#             if hasattr(st, "rerun"):
#                 st.rerun()
#             else:
#                 try:
#                     st.experimental_rerun()
#                 except Exception:
#                     # If rerun is not available for some reason, continue without rerunning.
#                     pass

#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== REPORTS ==========
#     elif page == "Reports":
#         st.markdown('<div class="block-container">', unsafe_allow_html=True)
#         st.header("📄 Auto-Generated Business Reports")
#         if not os.path.exists(REPORTS_FOLDER):
#             st.warning("Reports folder not found — create a 'reports' folder.")
#         else:
#             report_files = [f for f in os.listdir(REPORTS_FOLDER) if f.lower().endswith((".txt", ".csv", ".png", ".jpg", ".jpeg"))]
#             if not report_files:
#                 st.info("No reports yet. Generate predictions and export to reports/")
#             else:
#                 selected = st.selectbox("Select report", report_files)
#                 path = os.path.join(REPORTS_FOLDER, selected)
#                 if selected.lower().endswith('.txt'):
#                     with open(path,'r') as f:
#                         st.text_area('Preview', f.read(), height=350)
#                         st.download_button('⬇ Download TXT', open(path,'r').read(), file_name=selected)
#                 elif selected.lower().endswith('.csv'):
#                     rdf = pd.read_csv(path)
#                     st.dataframe(rdf)
#                     with open(path,'rb') as f:
#                         st.download_button('⬇ Download CSV', f.read(), file_name=selected)
#                 else:
#                     st.image(path, use_container_width=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     # ========== (OPTIONAL) OLD RULE-BASED CHATBOT - REMOVED FOR CLARITY ==========
#     # If you want to keep the old chatbot, it can go here as a simple block.
#     # But since you have the powerful Groq one now, I've left it out to avoid duplicates.

# else:
#     st.info("⚠ Upload a dataset to access full dashboard.")

# # Footer
# st.markdown("<hr>", unsafe_allow_html=True)
# st.caption("© 2025 SellSense • Neon Edition • Developed by Pornima Ingavale")/
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
import os
import numpy as np
import time
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
import base64
from collections import Counter, defaultdict
import streamlit.components.v1 as components
from groq import Groq

# Create a single Groq client (reused across requests)
# Ensure you have set the environment variable GROQ_API_KEY
groq_client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

def ask_groq_chat(messages, model="llama-3.3-70b-versatile"):
    """
    messages: list of {"role": "system"|"user"|"assistant", "content": str}
    returns: assistant reply string
    """
    chat_completion = groq_client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
        max_tokens=512,
    )
    return chat_completion.choices[0].message.content

# ---------------------------
# 🌌 Neon Cyberpunk Global UI
# ---------------------------
neon_css = r"""
<style>
:root{
  --neon-1: #00ffe1;
  --neon-2: #9d00ff;
  --bg: #050008;
}
html, body, [data-testid="stAppViewContainer"] {
  background: var(--bg) !important;
  color: #e6f7ff;
}
.video-bg {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: -2;
  overflow: hidden;
}
.video-bg video {
  min-width: 100%;
  min-height: 100%;
  width: auto;
  height: auto;
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  filter: saturate(1.1) contrast(1.03) brightness(0.55);
}
.block-container {
  background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.02));
  border-radius: 16px;
  padding: 20px;
  border: 1px solid rgba(157,0,255,0.12);
  box-shadow: 0 6px 40px rgba(157,0,255,0.08);
}
h1, h2, h3 { font-weight: 900; color: white; letter-spacing: 1px;}
.neon {
  font-size: 36px;
  font-weight: 900;
  color: white;
  text-transform: uppercase;
  text-shadow: 0 0 8px rgba(0,255,225,0.55), 0 0 24px rgba(157,0,255,0.18);
}
.stButton>button{
  background: linear-gradient(90deg,var(--neon-1),var(--neon-2));
  color: black;
  font-weight: 800;
  border-radius: 12px;
}
.small-muted{ color: rgba(230,247,255,0.7); font-size:13px }
</style>
"""

st.set_page_config(page_title="SellSense — Neon", layout="wide")
st.markdown(neon_css, unsafe_allow_html=True)

# ---------------------------
# Dynamic Model Path
# ---------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "blackfriday_sell_model_subset.pkl")
REPORTS_FOLDER = os.path.join(BASE_DIR, "reports")

# ---------------------------
# Landing / Welcome
# ---------------------------
if "welcome_done" not in st.session_state:
    st.session_state.welcome_done = False

if not st.session_state.welcome_done:
    video_path = os.path.join(BASE_DIR, "assets", "marketing.mp4")
    if os.path.exists(video_path):
        video_b64 = base64.b64encode(open(video_path, "rb").read()).decode()
        video_html = f"""
        <div class='video-bg'>
          <video autoplay muted loop playsinline>
            <source src='data:video/mp4;base64,{video_b64}' type='video/mp4'>
          </video>
        </div>
        """
        st.markdown(video_html, unsafe_allow_html=True)
    else:
        st.markdown("<div class='video-bg'></div>", unsafe_allow_html=True)

    st.markdown('<div class="block-container">', unsafe_allow_html=True)
    st.markdown('<div style="display:flex;align-items:center;justify-content:space-between">', unsafe_allow_html=True)
    st.markdown('<div><h1 class="neon">⚡ SellSense</h1><h3 class="small-muted">AI powered sales forecasting & retail intelligence</h3></div>', unsafe_allow_html=True)
    st.markdown('<div style="text-align:right">', unsafe_allow_html=True)
    if st.button("🚀 Enter Dashboard"):
        st.session_state.welcome_done = True
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ---------------------------
# Sidebar & Navigation
# ---------------------------
try:
    import importlib.util
    sidebar_path = os.path.join(os.path.dirname(__file__), "sidebar.py")
    spec = importlib.util.spec_from_file_location("sellsense_sidebar", sidebar_path)
    sidebar_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sidebar_mod)
    page, uploaded_file = sidebar_mod.render_sidebar()
except Exception as e:
    st.sidebar.title("🛍 SellSense Control Panel")
    st.sidebar.markdown("Neon UI • AI features")
    st.sidebar.caption("Developed by: Pornima Ingavale")
    page = st.sidebar.radio("Navigation", ["Dashboard", "Advanced Charts", "Customer Insights", "Business Intelligence", "Chatbot AI", "Reports"], index=0)
    uploaded_file = st.file_uploader("📂 Upload Sales CSV", type=["csv"])

# ---------------------------
# Helper Functions
# ---------------------------
def upgrade_chart(fig):
    try:
        fig.update_layout(
            template="plotly_dark",
            autosize=True,
            hovermode="x unified",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title_font_size=18,
            font=dict(color="#00ffff"),
            margin=dict(l=10, r=10, t=40, b=20)
        )
    except Exception:
        pass
    return fig

# ---------------------------
# Main App Logic
# ---------------------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("✔ File uploaded successfully!")

    # Load model and predict (for dashboard logic)
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            preds = model.predict(df)
            df["Predicted_Sales"] = preds
        except Exception:
            df["Predicted_Sales"] = np.nan
            if "Purchase" in df.columns:
                df["Predicted_Sales"] = df["Purchase"]
    else:
        if "Purchase" in df.columns:
            df["Predicted_Sales"] = df["Purchase"]
        else:
            df["Predicted_Sales"] = np.nan

    # Safe defaults
    if "Product_ID" not in df.columns:
        df["Product_ID"] = "P_UNKNOWN"
    if "User_ID" not in df.columns:
        df["User_ID"] = np.arange(len(df)).astype(str)

    # Layout Template for Animated Charts
    layout_template = "plotly_dark"
    neon_colors = ["#00eaff", "#ff00ff", "#39ff14", "#fefe33", "#8a2be2", "#ff1493"]

    # ========== DASHBOARD ==========
    if page == "Dashboard":
        st.markdown('<div class="block-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="neon">📊 Dashboard</h2>', unsafe_allow_html=True)
        st.markdown("### ⚡ Key Performance Indicators")
        
        # KPIs
        total_sales = df["Predicted_Sales"].sum() if "Predicted_Sales" in df.columns else 0
        avg_sales = df["Predicted_Sales"].mean() if "Predicted_Sales" in df.columns else 0
        
        k1, k2, k3 = st.columns(3)
        k1.metric("💰 Total Sales", f"₹ {total_sales:,.0f}")
        k2.metric("📉 Avg Transaction", f"₹ {avg_sales:,.0f}")
        k3.metric("📦 Total Transactions", len(df))
        
        st.markdown("---")
        st.info("👉 Navigate to **'Advanced Charts'** to view detailed visualizations and analytics.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ========== ADVANCED CHARTS ==========
    elif page == "Advanced Charts":
        st.markdown('<div class="block-container">', unsafe_allow_html=True)
        st.header("📊 Advanced Visualizations")
        
        st.markdown("Here you can find all key sales diagrams and analytics.")

        # 1) TOTAL SALES BY PRODUCT CATEGORY (BAR CHART)
        if "Product_Category_1" in df.columns:
            st.subheader("Sales by Product Category")
            sales_cat = df.groupby("Product_Category_1")["Predicted_Sales"].sum().reset_index()

            frames1 = []
            for i in range(1, 101, 10): # Optimized animation steps
                frames1.append(go.Frame(data=[go.Bar(
                    x=sales_cat["Product_Category_1"],
                    y=sales_cat["Predicted_Sales"] * (i/100),
                    marker=dict(color=neon_colors, line=dict(color="#00eaff", width=2)),
                    text=sales_cat["Predicted_Sales"] * (i/100),
                    textposition="outside"
                )]))

            fig1 = go.Figure(
                data=[go.Bar(x=sales_cat["Product_Category_1"], y=[0]*len(sales_cat))],
                layout=go.Layout(
                    title="<b>Total Sales by Product Category</b>",
                    template=layout_template,
                    updatemenus=[{"type": "buttons", "buttons": [{"label":"Play", "method":"animate", "args":[None]}]}],
                    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)"
                ),
                frames=frames1
            )
            st.plotly_chart(upgrade_chart(fig1), use_container_width=True)

        st.markdown("---")

        # 7) TOTAL SALES BY CITY CATEGORY (BAR CHART)
        if "City_Category" in df.columns:
            st.subheader("Sales by City Category")
            city_sales = df.groupby("City_Category")["Predicted_Sales"].sum().reset_index()

            frames7 = []
            for i in range(1, 101, 10):
                frames7.append(go.Frame(data=[go.Bar(
                    x=city_sales["City_Category"],
                    y=city_sales["Predicted_Sales"] * (i/100),
                    marker=dict(color="#00eaff", line=dict(color="#ff00ff", width=3)),
                    text=city_sales["Predicted_Sales"] * (i/100),
                    textposition="outside"
                )]))

            fig7 = go.Figure(
                data=[go.Bar(x=city_sales["City_Category"], y=[0]*len(city_sales))],
                layout=go.Layout(
                    title="<b>Total Sales by City Category</b>",
                    template=layout_template,
                    updatemenus=[{"type":"buttons", "buttons":[{"label":"Play", "method":"animate", "args":[None]}]}]
                ),
                frames=frames7
            )
            st.plotly_chart(upgrade_chart(fig7), use_container_width=True)

        st.markdown("---")

        # 2) SALES BY PRODUCT CATEGORY (LINE CHART)
        if "Product_Category_1" in df.columns:
            st.subheader("Sales Trends (Line Animation)")
            sales_cat = df.groupby("Product_Category_1")["Predicted_Sales"].sum().reset_index()
            x = sales_cat["Product_Category_1"]
            y = sales_cat["Predicted_Sales"]
            
            frames_line = []
            for i in range(1, len(y) + 1):
                frames_line.append(go.Frame(data=[go.Scatter(
                    x=x[:i], y=y[:i],
                    mode="lines+markers+text",
                    text=y[:i], textposition="top center",
                    line=dict(width=4, color="#ff00ff"),
                    marker=dict(size=10, color="#f3ff00", line=dict(width=3, color="#ff00ff"))
                )]))

            fig2 = go.Figure(
                data=[go.Scatter(x=[], y=[], mode="lines+markers")],
                layout=go.Layout(
                    title="<b>Sales by Product Category (Line)</b>",
                    template=layout_template,
                    updatemenus=[{"type":"buttons", "buttons":[{"label":"Play", "method":"animate", "args":[None]}]}]
                ),
                frames=frames_line
            )
            st.plotly_chart(upgrade_chart(fig2), use_container_width=True)

        st.markdown("---")

        # 3) INTERACTIVE CORRELATION (HEATMAP CHART)
        st.subheader("Data Correlation Heatmap")
        numeric_df = df.select_dtypes(include=[np.number])
        if not numeric_df.empty:
            corr = numeric_df.corr()
            fig3 = px.imshow(
                corr,
                text_auto=True,
                color_continuous_scale=["#000000", "#b300ff", "#ff00ff", "#00eaff"],
                template=layout_template
            )
            fig3.update_layout(title="<b>Correlation Heatmap</b>")
            st.plotly_chart(upgrade_chart(fig3), use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

    # ========== CUSTOMER INSIGHTS ==========
    elif page == "Customer Insights":
        st.markdown('<div class="block-container">', unsafe_allow_html=True)
        st.header("🧠 Customer Behavior Insights")
        
        # 4) GENDER DISTRIBUTION (PIE CHART) - Full width
        if "Gender" in df.columns:
            st.subheader("Gender Distribution (Pie)")
            gender_count = df["Gender"].value_counts().reset_index()
            gender_count.columns = ["Gender", "Count"]
            pie_colors = ["#00eaff", "#ff00ff"] 

            frames4 = []
            for i in range(1, 101, 10):
                frames4.append(go.Frame(data=[go.Pie(
                    labels=gender_count["Gender"],
                    values=gender_count["Count"] * (i / 100),
                    hole=0.45,
                    rotation=i * 3.6,
                    marker=dict(colors=pie_colors, line=dict(color="#ffffff", width=3)),
                    textinfo="label+percent"
                )]))

            fig4 = go.Figure(
                data=[go.Pie(labels=gender_count["Gender"], values=[0, 0], hole=0.45, marker=dict(colors=pie_colors))],
                layout=go.Layout(
                    title="<b>Gender Distribution</b>",
                    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#00ffff", size=15),
                    updatemenus=[{"type": "buttons", "buttons": [{"label": "Play", "method": "animate", "args": [None]}]}],
                ),
                frames=frames4
            )
            st.plotly_chart(fig4, use_container_width=True)

        st.markdown("---")

        # 5) PURCHASE BY AGE (BAR CHART) - Full width
        if "Age" in df.columns:
            st.subheader("Purchase by Age Group")
            age_purchase = df.groupby("Age")["Predicted_Sales"].sum().reset_index()

            frames5 = []
            for i in range(1, 101, 10):
                frames5.append(go.Frame(data=[go.Bar(
                    x=age_purchase["Age"],
                    y=age_purchase["Predicted_Sales"] * (i/100),
                    marker=dict(color="#ff1493", line=dict(color="#00eaff", width=3)),
                    text=age_purchase["Predicted_Sales"] * (i/100),
                    textposition="outside"
                )]))

            fig5 = go.Figure(
                data=[go.Bar(x=age_purchase["Age"], y=[0]*len(age_purchase))],
                layout=go.Layout(
                    title="<b>Purchase Distribution by Age</b>",
                    template=layout_template,
                    updatemenus=[{"type":"buttons", "buttons":[{"label":"Play", "method":"animate", "args":[None]}]}]
                ),
                frames=frames5
            )
            st.plotly_chart(upgrade_chart(fig5), use_container_width=True)
        
        st.markdown("---")

        # 6) PURCHASE VS CATEGORY BY GENDER - Full width
        if "Gender" in df.columns and "Product_Category_1" in df.columns:
            st.subheader("Purchase Habits: Category vs Gender")
            gender_cat = df.groupby(["Gender","Product_Category_1"])["Predicted_Sales"].sum().reset_index()
            
            fig6 = px.bar(gender_cat, x="Product_Category_1", y="Predicted_Sales", color="Gender", barmode="group",
                          color_discrete_sequence=neon_colors, template="plotly_dark")
            st.plotly_chart(upgrade_chart(fig6), use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # ========== BUSINESS INTELLIGENCE ==========
    elif page == "Business Intelligence":
        st.markdown('<div class="block-container">', unsafe_allow_html=True)
        st.header("💡 Business Intelligence — Personas & Recommendations")

        # Customer Persona Generator
        st.subheader("🧩 Customer Persona Generator (KMeans)")
        with st.spinner("Generating personas..."):
            features = []
            cat_cols = []
            if "Age" in df.columns: features.append("Age")
            if "Gender" in df.columns: cat_cols.append("Gender")
            if "City_Category" in df.columns: cat_cols.append("City_Category")
            if "Occupation" in df.columns: cat_cols.append("Occupation")
            if "Product_Category_1" in df.columns: features.append("Product_Category_1")

            prep_cols = features + cat_cols
            if len(prep_cols) > 0:
                try:
                    df_persona = df[prep_cols].copy()
                    df_persona = df_persona.fillna(method='ffill').fillna("Unknown")
                    
                    numeric_feats = [c for c in df_persona.columns if df_persona[c].dtype in ("int64", "float64")]
                    cat_feats = [c for c in df_persona.columns if c not in numeric_feats]

                    transformers = []
                    if numeric_feats: transformers.append(("num", StandardScaler(), numeric_feats))
                    if cat_feats: transformers.append(("cat", OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_feats))

                    if transformers:
                        ct = ColumnTransformer(transformers)
                        X = ct.fit_transform(df_persona)
                        k = st.slider("Select number of personas (k)", 2, 6, 3)
                        km = KMeans(n_clusters=k, random_state=42)
                        clusters = km.fit_predict(X)
                        df["persona_cluster"] = clusters

                        personas = []
                        for c in range(k):
                            group = df[df["persona_cluster"] == c]
                            summary = {"Persona ID": int(c), "Members": len(group)}
                            for col in cat_cols:
                                try: summary[col] = group[col].mode().iloc[0]
                                except: summary[col] = "-"
                            for col in numeric_feats:
                                summary[col + "_mean"] = round(group[col].mean(), 2)
                            personas.append(summary)

                        st.success("🎉 Personas generated successfully!")
                        st.table(pd.DataFrame(personas))
                except Exception as e:
                    st.error("Persona generation failed: " + str(e))
            else:
                st.warning("⚠ No usable columns found for persona creation.")

        st.markdown("---")

        # Product Recommendation Engine
        st.subheader("🛒 Product Recommendation Engine")
        with st.spinner("Building recommendation model..."):
            try:
                # Use Purchase or Predicted_Sales for top products
                target_col = "Predicted_Sales" if "Predicted_Sales" in df.columns else "Purchase"
                top_products = df.groupby('Product_ID')[target_col].sum().sort_values(ascending=False).head(5)
                top_products = top_products.reset_index().rename(columns={target_col:'Total_Sales'})
                
                st.markdown("**Top 5 Products to promote:**")
                st.table(top_products)
            except Exception as e:
                st.error(f"Failed to generate top products: {e}")

        st.markdown('</div>', unsafe_allow_html=True)

    # ========== CHATBOT AI (GROQ LLAMA 3) ==========
    elif page == "Chatbot AI":
     st.markdown('<div class="block-container">', unsafe_allow_html=True)
     st.header("🤖 Chatbot AI (Groq Llama 3)")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [{
            "role": "assistant",
            "content": "Hi! I am your SellSense Llama 3 assistant. Ask me anything about your sales data."
        }]

    # ================= CONTEXT BUILDER =================
    data_context = ""

    if "Predicted_Sales" in df.columns and "Product_ID" in df.columns:

        total_sales = df["Predicted_Sales"].sum()

        product_sales = df.groupby("Product_ID")["Predicted_Sales"].sum()

        best_product = product_sales.idxmax()
        best_sales = product_sales.max()

        lowest_product = product_sales.idxmin()
        lowest_sales = product_sales.min()

        data_context = f"""
Total predicted sales: {total_sales:.0f}
Total rows: {len(df)}

Best selling Product ID: {best_product} with sales {best_sales}
Lowest selling Product ID: {lowest_product} with sales {lowest_sales}

Available Product IDs: {df['Product_ID'].unique()[:10]}
"""

    # ================= CHAT HISTORY =================
    for msg in st.session_state.chat_history:
        role_label = "**AI:**" if msg["role"] == "assistant" else "**You:**"
        st.markdown(f"{role_label} {msg['content']}")

    user_query = st.text_input("Ask the SellSense AI:", key="chatbot_ai_input")

    if st.button("Send", key="chatbot_ai_send") and user_query.strip():

        system_prompt = "You are SellSense, a retail AI analyst. Use the context provided."

        user_content = f"""
Question: {user_query}

Context:
{data_context}
"""

        messages = [{"role": "system", "content": system_prompt}] + \
                   st.session_state.chat_history + \
                   [{"role": "user", "content": user_content}]

        try:
            ai_reply = ask_groq_chat(messages)
        except Exception as e:
            ai_reply = f"Error: {e}"

        st.session_state.chat_history.append({"role": "user", "content": user_query})
        st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})

        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # ========== REPORTS ==========
    if page == "Reports":
        st.markdown('<div class="block-container">', unsafe_allow_html=True)
        st.header("📄 Auto-Generated Business Reports")
        if not os.path.exists(REPORTS_FOLDER):
            st.warning("Reports folder not found.")
        else:
            report_files = [f for f in os.listdir(REPORTS_FOLDER) if f.lower().endswith((".txt", ".csv"))]
            if not report_files:
                st.info("No reports yet.")
            else:
                selected = st.selectbox("Select report", report_files)
                path = os.path.join(REPORTS_FOLDER, selected)
                with open(path,'rb') as f:
                    st.download_button('⬇ Download', f.read(), file_name=selected)
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.info("⚠ Upload a dataset to access full dashboard.")

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.caption("© 2025 SellSense • Neon Edition • Developed by Pornima Ingavale")

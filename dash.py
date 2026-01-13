import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(page_title="Risk Register Dashboard", layout="wide")

# App Title and Description
st.title("Risk Register Dashboard")
st.markdown("""Created by Amritesh Shrivastava""")

# --- 1. Upload Functionality ---
st.sidebar.header("Upload Data")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type=["csv"])

# Function to load data (cached for performance)
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        
        # Ensure necessary columns exist
        required_columns = ['Likelihood', 'Impact', 'Risk Category', 'Risk Owner', 'Status', 'Risk Score']
        missing_cols = [col for col in required_columns if col not in df.columns]
        
        if missing_cols:
            st.error(f"The uploaded CSV is missing the following required columns: {', '.join(missing_cols)}")
        else:
            # --- 2. Sidebar Filters ---
            st.sidebar.subheader("Filter Data")
            
            # Filter by Status
            status_options = df['Status'].unique().tolist()
            selected_status = st.sidebar.multiselect("Select Status", status_options, default=status_options)
            
            # Filter by Risk Owner
            owner_options = df['Risk Owner'].unique().tolist()
            selected_owners = st.sidebar.multiselect("Select Risk Owner", owner_options, default=owner_options)
            
            # Apply Filters
            filtered_df = df[
                (df['Status'].isin(selected_status)) & 
                (df['Risk Owner'].isin(selected_owners))
            ]
            
            # --- 3. Top-Level KPIs ---
            st.subheader("Key Metrics")
            col1, col2, col3, col4 = st.columns(4)
            
            total_risks = len(filtered_df)
            high_risks = len(filtered_df[filtered_df['Risk Score'] >= 15]) # Assuming 15+ is High
            avg_score = filtered_df['Risk Score'].mean() if total_risks > 0 else 0
            open_risks = len(filtered_df[filtered_df['Status'] == 'Open'])
            
            col1.metric("Total Risks", total_risks)
            col2.metric("High Risks (Score ≥ 15)", high_risks)
            col3.metric("Avg Risk Score", f"{avg_score:.2f}")
            col4.metric("Open Risks", open_risks)
            
            st.markdown("---")

            # --- 4. Heatmatrix (Risk Matrix) ---
            st.subheader("Risk Heat Matrix")
            
            # A. Calculate Counts (The number displayed in the cell)
            heatmap_counts = pd.crosstab(
                filtered_df['Impact'], 
                filtered_df['Likelihood']
            ).reindex(index=[5,4,3,2,1], columns=[1,2,3,4,5], fill_value=0)

            # B. Define the background color matrix (Risk Score = Impact * Likelihood)
            # We construct a 5x5 grid where the value is the product of axes.
            y_axis = [5, 4, 3, 2, 1] # Impact
            x_axis = [1, 2, 3, 4, 5] # Likelihood
            z_risk_score = [[y * x for x in x_axis] for y in y_axis]
            
            # C. Create the Heatmap using Graph Objects for fine control
            # z = Risk Score (determines color)
            # text = Counts (determines label)
            fig_heatmap = go.Figure(data=go.Heatmap(
                z=z_risk_score,                
                x=x_axis,                     
                y=y_axis,                     
                text=heatmap_counts.values,   
                texttemplate="%{text}",       
                textfont={"size": 16},
                colorscale="RdYlGn_r",        # Red-Yellow-Green Reversed (Green=Low, Red=High)
                showscale=True,
                xgap=3,                       # Gaps for grid appearance
                ygap=3,
                hovertemplate="<b>Impact:</b> %{y}<br><b>Likelihood:</b> %{x}<br><b>Risk Score:</b> %{z}<br><b>Count:</b> %{text}<extra></extra>"
            ))
            
            fig_heatmap.update_layout(
                title="Risk Matrix (Background Color = Severity, Number = Risk Count)",
                xaxis_title="Likelihood",
                yaxis_title="Impact",
                height=500
            )
            
            st.plotly_chart(fig_heatmap, use_container_width=True)
            
            # --- 5. Relevant Analytics (Bar Graphs) ---
            st.subheader("Risk Analytics")
            
            row1_col1, row1_col2 = st.columns(2)
            
            with row1_col1:
                # Bar Graph: Risks by Category
                category_counts = filtered_df['Risk Category'].value_counts().reset_index()
                category_counts.columns = ['Risk Category', 'Count']
                
                fig_cat = px.bar(
                    category_counts, 
                    x='Risk Category', 
                    y='Count', 
                    title="Risks by Category",
                    color='Count',
                    color_continuous_scale='Blues'
                )
                st.plotly_chart(fig_cat, use_container_width=True)
                
            with row1_col2:
                # Bar Graph: Risks by Owner
                owner_counts = filtered_df['Risk Owner'].value_counts().reset_index()
                owner_counts.columns = ['Risk Owner', 'Count']
                
                fig_owner = px.bar(
                    owner_counts, 
                    x='Risk Owner', 
                    y='Count', 
                    title="Risks by Owner",
                    color='Count',
                    color_continuous_scale='Greens'
                )
                st.plotly_chart(fig_owner, use_container_width=True)

            row2_col1, row2_col2 = st.columns(2)
            
            with row2_col1:
                 # Bar Graph: Risks by Status
                status_counts = filtered_df['Status'].value_counts().reset_index()
                status_counts.columns = ['Status', 'Count']
                
                fig_status = px.bar(
                    status_counts, 
                    x='Status', 
                    y='Count', 
                    title="Risk Status Distribution",
                    color='Status'
                )
                st.plotly_chart(fig_status, use_container_width=True)

            #with row2_col2:
                 # Scatter: Impact vs Likelihood detailed view
             #    fig_scatter = px.scatter(
              ##      x="Likelihood",
                #     y="Impact",
                 #    size="Risk Score",
                  #   color="Risk Category",
                   ###marginal_x="histogram", 
                     #marginal_y="histogram"
                 #)
                 #st.plotly_chart(fig_scatter, use_container_width=True)

            # --- 6. Data Table ---
            with st.expander("View Raw Data"):
                st.dataframe(filtered_df)

    except Exception as e:
        st.error(f"Error processing file: {e}")
else:
    st.info("Awaiting CSV file upload. Please upload a file with columns: Risk ID, Title, Risk Owner, Risk Category, Likelihood, Impact, Risk Score, Status.")
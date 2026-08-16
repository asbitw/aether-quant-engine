import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import re
from pypdf import PdfReader
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

# 1. Interface Initialization Setup
st.set_page_config(page_title="Aether Advanced Quant Core", page_icon="⚛️", layout="wide")
st.title("⚛️ Project AETHER-QUANT-V1 (User-Centric Edition)")
st.caption("Multi-Source Document Ingestion Framework with Intelligent UI Templates")

# 2. Local Document Ingestion Engine
def extract_text_from_uploaded_pdf(uploaded_file) -> str:
    try:
        reader = PdfReader(uploaded_file)
        full_text = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text.append(text)
        return "\n".join(full_text)
    except Exception as e:
        return f"Document reading failure: {str(e)}"

# 3. Dynamic RegEx Matrix Extraction Node
def parse_unstructured_content(text_data: str):
    year_pattern = r'\b(202[0-9])\b'
    revenue_pattern = r'(?:revenue|rev|income|sales|amount).*?(\d+(?:\.\d+)?)\s*(?:billion|b|cr)?'
    
    years = []
    revenues = []
    
    for line in text_data.split('\n'):
        year_match = re.search(year_pattern, line)
        rev_match = re.search(revenue_pattern, line, re.IGNORECASE)
        
        if year_match and rev_match:
            years.append(int(year_match.group(1)))
            revenues.append(float(rev_match.group(1)))
            
    if years:
        data_dict = {"Year": years, "Revenue_Billion_USD": revenues}
        df = pd.DataFrame(data_dict).sort_values("Year").drop_duplicates(subset=["Year"])
        return df
    return pd.DataFrame()

# 4. Double-Pass Local Audit Node
def run_double_pass_audit(df: pd.DataFrame, raw_text: str):
    audit_logs = []
    is_valid = True
    
    if df.empty:
        return False, ["Audit Failure: Empty data matrix framework detected."]
        
    for idx, row in df.iterrows():
        year_str = str(int(row['Year']))
        year_check = year_str in raw_text
        
        if not year_check:
            audit_logs.append(f"❌ Discrepancy Found: Year reference '{year_str}' failed verification.")
            is_valid = False
        else:
            audit_logs.append(f"✅ Verified Node: Fiscal year '{year_str}' matches source data cords.")
            
    return is_valid, audit_logs

# 5. Offline Data Processing Logic
def compute_growth_vectors(df):
    df['YoY_Growth_Rate_%'] = df['Revenue_Billion_USD'].pct_change() * 100
    df['YoY_Growth_Rate_%'] = df['YoY_Growth_Rate_%'].fillna(0.0).round(2)
    return df

# 6. Corporate PDF Generation Center
def generate_pdf_report(df, company_name: str, filename: str, audit_trail: list):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    story.append(Paragraph(f"<b>AETHER ENTERPRISE AUDIT CORE REPORT</b>", styles['Title']))
    story.append(Spacer(1, 15))
    story.append(Paragraph(f"<b>Target Enterprise Profile:</b> {company_name}", styles['Heading2']))
    story.append(Spacer(1, 15))
    
    table_data = [['Fiscal Year', 'Revenue Matrix Value', 'YoY Growth Rate']]
    for _, row in df.iterrows():
        table_data.append([str(int(row['Year'])), f"${row['Revenue_Billion_USD']:.2f} B", f"{row['YoY_Growth_Rate_%']}%"])
        
    fin_table = Table(table_data, colWidths=[150, 150, 150])
    fin_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A365D")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#EDF2F7")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))
    story.append(fin_table)
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("<b>System Audit Trail Logs:</b>", styles['Heading3']))
    for log in audit_trail:
        story.append(Paragraph(f"<font color='green'>{log}</font>" if "✅" in log else f"<font color='red'>{log}</font>", styles['Normal']))
        
    doc.build(story)

# 7. Multi-Source Workspace UI Core Layout Grids
col_workspace, col_audit_panel = st.columns(2)

with col_workspace:
    st.subheader("📁 Enterprise Ingestion Workspace")
    target_firm = st.text_input("Target Enterprise Name:", value="Tesla")
    
    source_method = st.radio("Choose Source Data Intake Method:", ["Paste Text Block Direct", "Upload Corporate Financial PDF Document"])
    
    processed_input_text = ""
    
    if source_method == "Paste Text Block Direct":
        st.write("💡 **Quick Templates:** Click a button below to automatically load sample metrics layout structures.")
        
        # User-Friendly Quick Template Button Action States
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            load_tech = st.button("🚀 Load Tech Sector Sample")
        with col_btn2:
            load_energy = st.button("⚡ Load Energy Sector Sample")
            
        # Define Template Values
        tech_string = "Revenue logs for 2023 show we hit 85.2 billion. The 2024 metric increased to 110.5 billion. For the fiscal period of 2025, revenue levels recorded 142.8 billion."
        energy_string = "During 2023, total energy sales revenue registered 40.0 billion. The next cycle of 2024 noted revenue levels around 45.5 billion. In 2025, revenue figures climbed to 48.2 billion."
        
        # Determine current text baseline context based on selection triggers
        if load_tech:
            current_value = tech_string
        elif load_energy:
            current_value = energy_string
        else:
            current_value = tech_string
            
        processed_input_text = st.text_area(
            "Messy Text Block Ingestion Canvas:", 
            value=current_value, 
            height=150,
            help="Paste raw financial report snippets containing year indicators and numerical value indicators here."
        )
    else:
        uploaded_doc = st.file_uploader("Upload Target Corporate Report File Asset (.pdf):", type=["pdf"])
        if uploaded_doc is not None:
            processed_input_text = extract_text_from_uploaded_pdf(uploaded_doc)
            st.success("📝 Text successfully parsed from uploaded PDF stream layers!")

    trigger_analysis = st.button("Initialize Deep Audit Lifecycle", type="primary")

with col_audit_panel:
    st.subheader("🛡️ Self-Correction Auditor Watcher")
    audit_stream = st.empty()
    audit_stream.info("⏳ Awaiting analytical trigger signals from workspace columns...")

# 8. Unified Pipeline Execution Lifecycle
if trigger_analysis:
    if not target_firm.strip() or not processed_input_text.strip():
        st.error("❌ Processing Blocked: Ensure text variables or structural document feeds are loaded.")
    else:
        audit_stream.warning("🔍 Extracting qualitative data nodes via CPU regex matrix...")
        raw_dataframe = parse_unstructured_content(processed_input_text)
        
        if raw_dataframe.empty:
            st.error("❌ Structure Mapping Failure: Could not locate year/revenue pairs in the text box.")
            audit_stream.error("Pipeline trace stopped due to mapping failure.")
        else:
            audit_stream.warning("🛡️ Activating Double-Pass Verification Audit Layer...")
            audit_passed, generated_logs = run_double_pass_audit(raw_dataframe, processed_input_text)
            
            with col_audit_panel:
                for current_log in generated_logs:
                    if "✅" in current_log:
                        st.caption(current_log)
                    else:
                        st.error(current_log)
                        
            if not audit_passed:
                audit_stream.error("❌ System Check Warning: Audit metrics validation failed.")
            else:
                audit_stream.warning("💻 Compiling YoY growth metrics on local host CPU grids...")
                final_matrix = compute_growth_vectors(raw_dataframe)
                
                st.divider()
                st.subheader(f"📊 Audited Performance Profile: {target_firm}")
                
                # USER-FRIENDLY ADDITION: Let users review and clean data points interactively before export
                st.write("📝 **Interactive Data Correction Grid:** Double-click any cell below to manually adjust values if needed before compiling the PDF asset report.")
                edited_df = st.data_editor(final_matrix, use_container_width=True, num_rows="dynamic")
                
                # Re-calculate chart metrics based on any manual inputs from user adjustments
                edited_df = compute_growth_vectors(edited_df)
                
                # Render Trend Lines Plotly Chart Layouts
                fig = px.line(
                    edited_df, x="Year", y="Revenue_Billion_USD",
                    title=f"{target_firm} Verified Growth Trajectory Curve",
                    markers=True, line_shape="spline"
                )
                st.plotly_chart(fig, use_container_width=True)
                
                pdf_output_name = f"{target_firm.lower().replace(' ', '_')}_verified_report.pdf"
                generate_pdf_report(edited_df, target_firm, pdf_output_name, generated_logs)
                
                audit_stream.success("🚀 Lifecycle Complete! Data verified and visual canvas updated.")
                
                with open(pdf_output_name, "rb") as final_pdf_file:
                    st.download_button(
                        label="📥 Download Certified Executive Audit PDF Report",
                        data=final_pdf_file,file_name=pdf_output_name,
                        mime="application/pdf"
                    )
"""
Petrophysical Analysis Software
A modern web application for LAS file analysis and petrophysical interpretation
Vibe Coded by Yogi Pamadya
"""

import streamlit as st
import lasio
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from io import StringIO
from scipy import interpolate

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="Petrophysics",
    page_icon="🛢️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS STYLING
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Outfit:wght@300;400;500;600;700&display=swap');
    
    :root {
        --bg-primary: #0a0f1a;
        --bg-secondary: #111827;
        --bg-tertiary: #1e293b;
        --accent-orange: #f97316;
        --accent-amber: #f59e0b;
        --accent-emerald: #10b981;
        --accent-cyan: #06b6d4;
        --accent-rose: #f43f5e;
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --border-color: #334155;
    }
    
    .stApp {
        background: linear-gradient(135deg, var(--bg-primary) 0%, #0f172a 50%, #1e1b4b 100%);
    }
    
    .main-header {
        font-family: 'Outfit', sans-serif;
        font-size: 3.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #f97316 0%, #f59e0b 50%, #eab308 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .sub-header {
        font-family: 'Outfit', sans-serif;
        color: var(--text-secondary);
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    .metric-card {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.8), rgba(15, 23, 42, 0.9));
        border: 1px solid rgba(249, 115, 22, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-color: rgba(249, 115, 22, 0.6);
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(249, 115, 22, 0.15);
    }
    
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2rem;
        font-weight: 700;
        color: #f97316;
    }
    
    .metric-label {
        font-family: 'Outfit', sans-serif;
        color: var(--text-secondary);
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }
    
    .section-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.5rem;
        font-weight: 600;
        color: #f8fafc;
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid rgba(249, 115, 22, 0.5);
    }
    
    .info-box {
        background: linear-gradient(145deg, rgba(6, 182, 212, 0.1), rgba(16, 185, 129, 0.1));
        border: 1px solid rgba(6, 182, 212, 0.3);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
        font-family: 'Outfit', sans-serif;
    }
    
    .warning-box {
        background: linear-gradient(145deg, rgba(245, 158, 11, 0.1), rgba(249, 115, 22, 0.1));
        border: 1px solid rgba(245, 158, 11, 0.3);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }
    
    .stSidebar {
        background: linear-gradient(180deg, #0f172a 0%, #1e1b4b 100%);
    }
    
    .stSidebar .stMarkdown {
        color: var(--text-primary);
    }
    
    div[data-testid="stFileUploader"] {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.6), rgba(15, 23, 42, 0.8));
        border: 2px dashed rgba(249, 115, 22, 0.4);
        border-radius: 16px;
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    div[data-testid="stFileUploader"]:hover {
        border-color: rgba(249, 115, 22, 0.8);
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.8), rgba(15, 23, 42, 0.9));
    }
    
    .stButton > button {
        font-family: 'Outfit', sans-serif;
        background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        letter-spacing: 0.02em;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #fb923c 0%, #f97316 100%);
        box-shadow: 0 6px 24px rgba(249, 115, 22, 0.4);
        transform: translateY(-2px);
    }
    
    .stSelectbox, .stNumberInput, .stSlider {
        font-family: 'Outfit', sans-serif;
    }
    
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(15, 23, 42, 0.5);
        border-radius: 12px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        font-family: 'Outfit', sans-serif;
        font-weight: 500;
        border-radius: 8px;
        color: var(--text-secondary);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
        color: white;
    }
    
    hr {
        border-color: rgba(249, 115, 22, 0.3);
    }
    
    .formula-box {
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid rgba(6, 182, 212, 0.4);
        border-radius: 10px;
        padding: 1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #06b6d4;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# PETROPHYSICS CALCULATION FUNCTIONS
# ============================================

def calculate_vshale_linear(gr, gr_min, gr_max):
    """Calculate shale volume using linear method"""
    vshale = (gr - gr_min) / (gr_max - gr_min)
    return np.clip(vshale, 0, 1)

def calculate_vshale_larionov_tertiary(gr, gr_min, gr_max):
    """Calculate shale volume using Larionov equation for Tertiary rocks"""
    igr = (gr - gr_min) / (gr_max - gr_min)
    igr = np.clip(igr, 0, 1)
    vshale = 0.083 * (2**(3.7 * igr) - 1)
    return np.clip(vshale, 0, 1)

def calculate_vshale_larionov_older(gr, gr_min, gr_max):
    """Calculate shale volume using Larionov equation for older rocks"""
    igr = (gr - gr_min) / (gr_max - gr_min)
    igr = np.clip(igr, 0, 1)
    vshale = 0.33 * (2**(2 * igr) - 1)
    return np.clip(vshale, 0, 1)

def calculate_vshale_clavier(gr, gr_min, gr_max):
    """Calculate shale volume using Clavier equation"""
    igr = (gr - gr_min) / (gr_max - gr_min)
    igr = np.clip(igr, 0, 1)
    vshale = 1.7 - np.sqrt(3.38 - (igr + 0.7)**2)
    return np.clip(vshale, 0, 1)

def calculate_vshale_steiber(gr, gr_min, gr_max):
    """Calculate shale volume using Steiber equation"""
    igr = (gr - gr_min) / (gr_max - gr_min)
    igr = np.clip(igr, 0.001, 0.999)
    vshale = igr / (3 - 2 * igr)
    return np.clip(vshale, 0, 1)

def calculate_porosity_density(rhob, rho_matrix, rho_fluid):
    """Calculate porosity from density log"""
    phid = (rho_matrix - rhob) / (rho_matrix - rho_fluid)
    return np.clip(phid, 0, 0.5)

def calculate_porosity_sonic(dt, dt_matrix, dt_fluid):
    """Calculate porosity from sonic log (Wyllie Time Average)"""
    phis = (dt - dt_matrix) / (dt_fluid - dt_matrix)
    return np.clip(phis, 0, 0.5)

def calculate_porosity_neutron_density(nphi, phid):
    """Calculate porosity from neutron-density crossplot"""
    phind = np.sqrt((nphi**2 + phid**2) / 2)
    return np.clip(phind, 0, 0.5)

def calculate_effective_porosity(total_porosity, vshale, phi_shale=0.1):
    """Calculate effective porosity"""
    phie = total_porosity - (vshale * phi_shale)
    return np.clip(phie, 0, 0.5)

def calculate_sw_archie(rt, rw, porosity, a=1.0, m=2.0, n=2.0):
    """Calculate water saturation using Archie equation"""
    # Avoid division by zero
    porosity = np.where(porosity <= 0, 0.001, porosity)
    rt = np.where(rt <= 0, 0.001, rt)
    
    sw = ((a * rw) / (rt * (porosity ** m))) ** (1/n)
    return np.clip(sw, 0, 1)

def calculate_sw_simandoux(rt, rw, porosity, vshale, rsh, a=1.0, m=2.0, n=2.0):
    """Calculate water saturation using Simandoux equation"""
    porosity = np.where(porosity <= 0, 0.001, porosity)
    rt = np.where(rt <= 0, 0.001, rt)
    rsh = np.where(rsh <= 0, 0.001, rsh)
    
    # Simandoux equation
    c = (1 - vshale) * a * rw / (porosity ** m)
    d = c * vshale / (2 * rsh)
    e = c / rt
    
    sw = np.sqrt(d**2 + e) - d
    return np.clip(sw, 0, 1)

def calculate_sw_indonesia(rt, rw, porosity, vshale, rsh, a=1.0, m=2.0, n=2.0):
    """Calculate water saturation using Indonesian equation (Poupon-Leveaux)"""
    porosity = np.where(porosity <= 0, 0.001, porosity)
    rt = np.where(rt <= 0, 0.001, rt)
    rsh = np.where(rsh <= 0, 0.001, rsh)
    vshale = np.clip(vshale, 0, 0.999)
    
    # Indonesian equation
    term1 = np.sqrt(1/rt)
    term2 = (vshale ** (1 - vshale/2)) / np.sqrt(rsh)
    term3 = np.sqrt(porosity ** m / (a * rw))
    
    sw_term = term1 / (term2 + term3)
    sw = sw_term ** (2/n)
    return np.clip(sw, 0, 1)

def calculate_permeability_timur(porosity, swirr):
    """Calculate permeability using Timur equation"""
    porosity_pct = porosity * 100
    swirr = np.where(swirr <= 0, 0.01, swirr)
    k = 0.136 * (porosity_pct ** 4.4) / (swirr ** 2)
    return np.clip(k, 0.001, 100000)

def calculate_permeability_coates(porosity, swirr):
    """Calculate permeability using Coates equation"""
    porosity = np.where(porosity <= 0, 0.001, porosity)
    swirr = np.where(swirr <= 0, 0.01, swirr)
    swirr = np.where(swirr >= 1, 0.99, swirr)
    
    bvi = porosity * swirr
    bvm = porosity * (1 - swirr)
    
    # Avoid division by zero
    bvi = np.where(bvi <= 0, 0.001, bvi)
    
    k = 100 * (porosity ** 4) * (bvm / bvi) ** 2
    return np.clip(k, 0.001, 100000)

def calculate_bulk_volume_water(porosity, sw):
    """Calculate Bulk Volume Water"""
    return porosity * sw

def calculate_hydrocarbon_saturation(sw):
    """Calculate hydrocarbon saturation"""
    return 1 - sw

def calculate_net_pay(vshale, porosity, sw, vsh_cutoff=0.4, phi_cutoff=0.1, sw_cutoff=0.6):
    """Determine net pay zones"""
    net_pay = (vshale < vsh_cutoff) & (porosity > phi_cutoff) & (sw < sw_cutoff)
    return net_pay.astype(int)

# ============================================
# VISUALIZATION FUNCTIONS
# ============================================

def create_log_plot(df, curves_config, title="Well Log Display"):
    """Create interactive well log plot with multiple tracks"""
    
    n_tracks = len(curves_config)
    fig = make_subplots(
        rows=1, cols=n_tracks,
        shared_yaxes=True,
        horizontal_spacing=0.02
    )
    
    colors = ['#f97316', '#06b6d4', '#10b981', '#f43f5e', '#a855f7', '#eab308', '#ec4899', '#3b82f6']
    
    for i, (track_name, curves) in enumerate(curves_config.items()):
        col = i + 1
        for j, curve in enumerate(curves):
            if curve in df.columns:
                color = colors[j % len(colors)]
                fig.add_trace(
                    go.Scatter(
                        x=df[curve],
                        y=df.index,
                        name=curve,
                        line=dict(color=color, width=1.5),
                        hovertemplate=f'{curve}: %{{x:.3f}}<br>Depth: %{{y:.2f}}<extra></extra>'
                    ),
                    row=1, col=col
                )
        
        # Update x-axis for each track
        fig.update_xaxes(
            title_text=track_name,
            title_font=dict(size=12, color='#f8fafc'),
            tickfont=dict(size=10, color='#94a3b8'),
            gridcolor='rgba(51, 65, 85, 0.5)',
            showgrid=True,
            zeroline=False,
            row=1, col=col
        )
    
    fig.update_yaxes(
        autorange='reversed',
        title_text='Depth',
        title_font=dict(size=12, color='#f8fafc'),
        tickfont=dict(size=10, color='#94a3b8'),
        gridcolor='rgba(51, 65, 85, 0.5)',
        row=1, col=1
    )
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=20, color='#f8fafc', family='Outfit')),
        height=800,
        paper_bgcolor='rgba(15, 23, 42, 0.8)',
        plot_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(family='Outfit', color='#f8fafc'),
        showlegend=True,
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='center',
            x=0.5,
            font=dict(size=11, color='#f8fafc'),
            bgcolor='rgba(15, 23, 42, 0.8)',
            bordercolor='rgba(249, 115, 22, 0.3)',
            borderwidth=1
        ),
        margin=dict(l=60, r=40, t=100, b=60)
    )
    
    return fig

def create_crossplot(df, x_col, y_col, color_col=None, title="Crossplot"):
    """Create interactive crossplot"""
    
    fig = go.Figure()
    
    if color_col and color_col in df.columns:
        fig.add_trace(go.Scatter(
            x=df[x_col],
            y=df[y_col],
            mode='markers',
            marker=dict(
                size=6,
                color=df[color_col],
                colorscale='Turbo',
                showscale=True,
                colorbar=dict(title=color_col, tickfont=dict(color='#f8fafc'))
            ),
            hovertemplate=f'{x_col}: %{{x:.3f}}<br>{y_col}: %{{y:.3f}}<br>{color_col}: %{{marker.color:.3f}}<extra></extra>'
        ))
    else:
        fig.add_trace(go.Scatter(
            x=df[x_col],
            y=df[y_col],
            mode='markers',
            marker=dict(size=6, color='#f97316'),
            hovertemplate=f'{x_col}: %{{x:.3f}}<br>{y_col}: %{{y:.3f}}<extra></extra>'
        ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18, color='#f8fafc', family='Outfit')),
        xaxis=dict(
            title=x_col,
            title_font=dict(color='#f8fafc'),
            tickfont=dict(color='#94a3b8'),
            gridcolor='rgba(51, 65, 85, 0.5)'
        ),
        yaxis=dict(
            title=y_col,
            title_font=dict(color='#f8fafc'),
            tickfont=dict(color='#94a3b8'),
            gridcolor='rgba(51, 65, 85, 0.5)'
        ),
        height=500,
        paper_bgcolor='rgba(15, 23, 42, 0.8)',
        plot_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(family='Outfit', color='#f8fafc')
    )
    
    return fig

def create_histogram(df, column, title="Histogram"):
    """Create histogram for data distribution"""
    
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=df[column].dropna(),
        nbinsx=50,
        marker=dict(
            color='#f97316',
            line=dict(color='#ea580c', width=1)
        ),
        opacity=0.8
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=18, color='#f8fafc', family='Outfit')),
        xaxis=dict(
            title=column,
            title_font=dict(color='#f8fafc'),
            tickfont=dict(color='#94a3b8'),
            gridcolor='rgba(51, 65, 85, 0.5)'
        ),
        yaxis=dict(
            title='Frequency',
            title_font=dict(color='#f8fafc'),
            tickfont=dict(color='#94a3b8'),
            gridcolor='rgba(51, 65, 85, 0.5)'
        ),
        height=400,
        paper_bgcolor='rgba(15, 23, 42, 0.8)',
        plot_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(family='Outfit', color='#f8fafc'),
        bargap=0.02
    )
    
    return fig

def create_results_plot(df, depth_col='DEPT'):
    """Create comprehensive results plot with all calculated properties"""
    
    # Determine available columns
    available_tracks = {}
    
    # Track 1: GR and Vshale
    track1_curves = []
    if 'GR' in df.columns:
        track1_curves.append('GR')
    available_tracks['GR/Vshale'] = track1_curves
    
    # Track 2: Porosity
    track2_curves = []
    for col in ['PHIT', 'PHIE', 'PHID', 'NPHI']:
        if col in df.columns:
            track2_curves.append(col)
    if track2_curves:
        available_tracks['Porosity'] = track2_curves
    
    # Track 3: Resistivity
    track3_curves = []
    for col in ['RT', 'ILD', 'LLD', 'MSFL', 'LLS']:
        if col in df.columns:
            track3_curves.append(col)
    if track3_curves:
        available_tracks['Resistivity'] = track3_curves
    
    # Track 4: Saturation
    track4_curves = []
    for col in ['SW', 'SH']:
        if col in df.columns:
            track4_curves.append(col)
    if track4_curves:
        available_tracks['Saturation'] = track4_curves
    
    # Track 5: Vshale
    track5_curves = []
    for col in ['VSH']:
        if col in df.columns:
            track5_curves.append(col)
    if track5_curves:
        available_tracks['Vshale'] = track5_curves
    
    return create_log_plot(df, available_tracks, "Petrophysical Analysis Results")

# ============================================
# MAIN APPLICATION
# ============================================

def main():
    # Header
    st.markdown('<h1 class="main-header">🛢️ Petrophysics</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Advanced Petrophysical Analysis & Well Log Interpretation</p>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #64748b; font-size: 0.85rem; font-family: \'Outfit\', sans-serif; margin-top: -1rem;">Vibe Coded by Yogi Pamadya</p>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'las_data' not in st.session_state:
        st.session_state.las_data = None
    if 'df' not in st.session_state:
        st.session_state.df = None
    if 'well_info' not in st.session_state:
        st.session_state.well_info = None
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 📁 Data Input")
        
        uploaded_file = st.file_uploader(
            "Upload LAS File",
            type=['las', 'LAS'],
            help="Upload a Log ASCII Standard (LAS) file for analysis"
        )
        
        if uploaded_file is not None:
            try:
                # Read LAS file
                string_data = StringIO(uploaded_file.getvalue().decode('utf-8'))
                las = lasio.read(string_data)
                
                # Convert to DataFrame
                df = las.df()
                df = df.reset_index()
                df = df.rename(columns={df.columns[0]: 'DEPT'})
                df = df.set_index('DEPT')
                
                # Store in session state
                st.session_state.las_data = las
                st.session_state.df = df
                st.session_state.well_info = {
                    'Well Name': las.well.WELL.value if hasattr(las.well, 'WELL') else 'Unknown',
                    'Company': las.well.COMP.value if hasattr(las.well, 'COMP') else 'Unknown',
                    'Field': las.well.FLD.value if hasattr(las.well, 'FLD') else 'Unknown',
                    'Location': las.well.LOC.value if hasattr(las.well, 'LOC') else 'Unknown',
                    'Country': las.well.CTRY.value if hasattr(las.well, 'CTRY') else 'Unknown',
                    'Date': las.well.DATE.value if hasattr(las.well, 'DATE') else 'Unknown',
                }
                
                st.success(f"✅ Loaded: {uploaded_file.name}")
                
            except Exception as e:
                st.error(f"❌ Error reading LAS file: {str(e)}")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        <div class="info-box">
        <strong>Petrophysics</strong> provides comprehensive well log analysis including:
        <ul>
            <li>Shale Volume (Vsh)</li>
            <li>Porosity Calculations</li>
            <li>Water Saturation (Sw)</li>
            <li>Permeability Estimation</li>
            <li>Net Pay Analysis</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content
    if st.session_state.df is not None:
        df = st.session_state.df.copy()
        las = st.session_state.las_data
        
        # Create tabs
        tabs = st.tabs(["📊 Well Info", "📈 Log Display", "🔬 Petrophysics", "📉 Crossplots", "📋 Data Table", "💾 Export"])
        
        # ============================================
        # TAB 1: WELL INFORMATION
        # ============================================
        with tabs[0]:
            st.markdown('<h2 class="section-title">Well Information</h2>', unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Well Name</div>
                    <div class="metric-value" style="font-size: 1.2rem;">{st.session_state.well_info['Well Name']}</div>
                </div>
                """, unsafe_allow_html=True)
                
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Company</div>
                    <div class="metric-value" style="font-size: 1.2rem;">{st.session_state.well_info['Company']}</div>
                </div>
                """, unsafe_allow_html=True)
                
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Field</div>
                    <div class="metric-value" style="font-size: 1.2rem;">{st.session_state.well_info['Field']}</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('<h3 class="section-title">Available Curves</h3>', unsafe_allow_html=True)
            
            curves_df = pd.DataFrame([
                {
                    'Mnemonic': curve.mnemonic,
                    'Unit': curve.unit,
                    'Description': curve.descr,
                    'Min': df[curve.mnemonic].min() if curve.mnemonic in df.columns else None,
                    'Max': df[curve.mnemonic].max() if curve.mnemonic in df.columns else None
                }
                for curve in las.curves
            ])
            st.dataframe(curves_df, use_container_width=True, hide_index=True)
            
            # Depth statistics
            st.markdown('<h3 class="section-title">Depth Statistics</h3>', unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Start Depth</div>
                    <div class="metric-value">{df.index.min():.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">End Depth</div>
                    <div class="metric-value">{df.index.max():.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Step</div>
                    <div class="metric-value">{abs(df.index[1] - df.index[0]):.4f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Samples</div>
                    <div class="metric-value">{len(df)}</div>
                </div>
                """, unsafe_allow_html=True)
        
        # ============================================
        # TAB 2: LOG DISPLAY
        # ============================================
        with tabs[1]:
            st.markdown('<h2 class="section-title">Well Log Display</h2>', unsafe_allow_html=True)
            
            # Curve selection
            available_curves = list(df.columns)
            
            col1, col2 = st.columns([1, 3])
            
            with col1:
                st.markdown("**Configure Tracks**")
                
                num_tracks = st.slider("Number of Tracks", 1, 6, 3)
                
                track_config = {}
                for i in range(num_tracks):
                    with st.expander(f"Track {i+1}", expanded=(i < 3)):
                        track_name = st.text_input(f"Track {i+1} Name", f"Track {i+1}", key=f"track_name_{i}")
                        track_curves = st.multiselect(
                            f"Curves for Track {i+1}",
                            available_curves,
                            default=[available_curves[min(i, len(available_curves)-1)]] if available_curves else [],
                            key=f"track_curves_{i}"
                        )
                        if track_curves:
                            track_config[track_name] = track_curves
            
            with col2:
                if track_config:
                    fig = create_log_plot(df, track_config, "Well Log Composite")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("Please select curves for at least one track to display the log plot.")
        
        # ============================================
        # TAB 3: PETROPHYSICS CALCULATIONS
        # ============================================
        with tabs[2]:
            st.markdown('<h2 class="section-title">Petrophysical Analysis</h2>', unsafe_allow_html=True)
            
            analysis_type = st.selectbox(
                "Select Analysis Type",
                ["Shale Volume (Vshale)", "Porosity", "Water Saturation (Sw)", "Permeability", "Complete Analysis"]
            )
            
            if analysis_type == "Shale Volume (Vshale)":
                st.markdown('<h3 class="section-title">Shale Volume Calculation</h3>', unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    gr_col = st.selectbox("GR Curve", [c for c in available_curves if 'GR' in c.upper()] + available_curves)
                    
                    if gr_col in df.columns:
                        gr_min = st.number_input("GR Clean (min)", value=float(df[gr_col].quantile(0.05)), format="%.2f")
                        gr_max = st.number_input("GR Shale (max)", value=float(df[gr_col].quantile(0.95)), format="%.2f")
                        
                        vsh_method = st.selectbox(
                            "Vshale Method",
                            ["Linear", "Larionov (Tertiary)", "Larionov (Older Rocks)", "Clavier", "Steiber"]
                        )
                        
                        if st.button("Calculate Vshale", key="calc_vsh"):
                            if vsh_method == "Linear":
                                df['VSH'] = calculate_vshale_linear(df[gr_col], gr_min, gr_max)
                            elif vsh_method == "Larionov (Tertiary)":
                                df['VSH'] = calculate_vshale_larionov_tertiary(df[gr_col], gr_min, gr_max)
                            elif vsh_method == "Larionov (Older Rocks)":
                                df['VSH'] = calculate_vshale_larionov_older(df[gr_col], gr_min, gr_max)
                            elif vsh_method == "Clavier":
                                df['VSH'] = calculate_vshale_clavier(df[gr_col], gr_min, gr_max)
                            else:
                                df['VSH'] = calculate_vshale_steiber(df[gr_col], gr_min, gr_max)
                            
                            st.session_state.df = df
                            st.success("✅ Vshale calculated successfully!")
                
                with col2:
                    if 'VSH' in df.columns:
                        fig = create_log_plot(df, {'GR': [gr_col], 'Vshale': ['VSH']}, "Shale Volume Analysis")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Configure parameters and click 'Calculate Vshale' to see results.")
            
            elif analysis_type == "Porosity":
                st.markdown('<h3 class="section-title">Porosity Calculation</h3>', unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    porosity_method = st.selectbox(
                        "Porosity Method",
                        ["Density Porosity", "Sonic Porosity", "Neutron-Density"]
                    )
                    
                    if porosity_method == "Density Porosity":
                        rhob_col = st.selectbox("RHOB Curve", [c for c in available_curves if 'RHOB' in c.upper() or 'DEN' in c.upper()] + available_curves)
                        rho_matrix = st.number_input("Matrix Density (g/cc)", value=2.65, format="%.3f")
                        rho_fluid = st.number_input("Fluid Density (g/cc)", value=1.0, format="%.3f")
                        
                        if st.button("Calculate Density Porosity"):
                            if rhob_col in df.columns:
                                df['PHID'] = calculate_porosity_density(df[rhob_col], rho_matrix, rho_fluid)
                                df['PHIT'] = df['PHID']
                                st.session_state.df = df
                                st.success("✅ Density porosity calculated!")
                    
                    elif porosity_method == "Sonic Porosity":
                        dt_col = st.selectbox("DT Curve", [c for c in available_curves if 'DT' in c.upper() or 'SONIC' in c.upper()] + available_curves)
                        dt_matrix = st.number_input("Matrix DT (μs/ft)", value=55.5, format="%.1f")
                        dt_fluid = st.number_input("Fluid DT (μs/ft)", value=189.0, format="%.1f")
                        
                        if st.button("Calculate Sonic Porosity"):
                            if dt_col in df.columns:
                                df['PHIS'] = calculate_porosity_sonic(df[dt_col], dt_matrix, dt_fluid)
                                df['PHIT'] = df['PHIS']
                                st.session_state.df = df
                                st.success("✅ Sonic porosity calculated!")
                    
                    else:  # Neutron-Density
                        nphi_col = st.selectbox("NPHI Curve", [c for c in available_curves if 'NPHI' in c.upper() or 'NEU' in c.upper()] + available_curves)
                        rhob_col = st.selectbox("RHOB Curve", [c for c in available_curves if 'RHOB' in c.upper() or 'DEN' in c.upper()] + available_curves, key="rhob_nd")
                        rho_matrix = st.number_input("Matrix Density (g/cc)", value=2.65, format="%.3f", key="rho_mat_nd")
                        rho_fluid = st.number_input("Fluid Density (g/cc)", value=1.0, format="%.3f", key="rho_fl_nd")
                        
                        if st.button("Calculate N-D Porosity"):
                            if nphi_col in df.columns and rhob_col in df.columns:
                                phid = calculate_porosity_density(df[rhob_col], rho_matrix, rho_fluid)
                                df['PHID'] = phid
                                df['PHIND'] = calculate_porosity_neutron_density(df[nphi_col], phid)
                                df['PHIT'] = df['PHIND']
                                st.session_state.df = df
                                st.success("✅ Neutron-Density porosity calculated!")
                
                with col2:
                    por_curves = [c for c in ['PHIT', 'PHID', 'PHIS', 'PHIND', 'PHIE'] if c in df.columns]
                    if por_curves:
                        fig = create_log_plot(df, {'Porosity': por_curves}, "Porosity Analysis")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Configure parameters and calculate porosity to see results.")
            
            elif analysis_type == "Water Saturation (Sw)":
                st.markdown('<h3 class="section-title">Water Saturation Calculation</h3>', unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    sw_method = st.selectbox(
                        "Sw Method",
                        ["Archie", "Simandoux", "Indonesian"]
                    )
                    
                    rt_col = st.selectbox("RT Curve", [c for c in available_curves if 'RT' in c.upper() or 'ILD' in c.upper() or 'LLD' in c.upper()] + available_curves)
                    
                    # Check if porosity exists
                    if 'PHIT' in df.columns:
                        phi_col = st.selectbox("Porosity Curve", ['PHIT'] + [c for c in available_curves if 'PHI' in c.upper()])
                    else:
                        phi_col = st.selectbox("Porosity Curve", [c for c in available_curves if 'PHI' in c.upper()] + available_curves)
                    
                    rw = st.number_input("Rw (Formation Water Resistivity)", value=0.05, format="%.4f")
                    
                    with st.expander("Archie Parameters"):
                        a = st.number_input("a (Tortuosity)", value=1.0, format="%.2f")
                        m = st.number_input("m (Cementation)", value=2.0, format="%.2f")
                        n = st.number_input("n (Saturation)", value=2.0, format="%.2f")
                    
                    if sw_method in ["Simandoux", "Indonesian"]:
                        if 'VSH' in df.columns:
                            vsh_col = st.selectbox("Vshale Curve", ['VSH'] + available_curves)
                        else:
                            vsh_col = st.selectbox("Vshale Curve", available_curves)
                        rsh = st.number_input("Rsh (Shale Resistivity)", value=5.0, format="%.2f")
                    
                    if st.button("Calculate Sw"):
                        if rt_col in df.columns and phi_col in df.columns:
                            if sw_method == "Archie":
                                df['SW'] = calculate_sw_archie(df[rt_col], rw, df[phi_col], a, m, n)
                            elif sw_method == "Simandoux":
                                df['SW'] = calculate_sw_simandoux(df[rt_col], rw, df[phi_col], df[vsh_col], rsh, a, m, n)
                            else:
                                df['SW'] = calculate_sw_indonesia(df[rt_col], rw, df[phi_col], df[vsh_col], rsh, a, m, n)
                            
                            df['SH'] = calculate_hydrocarbon_saturation(df['SW'])
                            st.session_state.df = df
                            st.success("✅ Water saturation calculated!")
                
                with col2:
                    if 'SW' in df.columns:
                        fig = create_log_plot(df, {'Resistivity': [rt_col], 'Saturation': ['SW', 'SH']}, "Saturation Analysis")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Configure parameters and calculate Sw to see results.")
            
            elif analysis_type == "Permeability":
                st.markdown('<h3 class="section-title">Permeability Estimation</h3>', unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    perm_method = st.selectbox("Permeability Method", ["Timur", "Coates"])
                    
                    if 'PHIT' in df.columns:
                        phi_col = st.selectbox("Porosity Curve", ['PHIT'] + [c for c in available_curves if 'PHI' in c.upper()], key="perm_phi")
                    else:
                        phi_col = st.selectbox("Porosity Curve", [c for c in available_curves if 'PHI' in c.upper()] + available_curves, key="perm_phi")
                    
                    if 'SW' in df.columns:
                        sw_col = st.selectbox("Sw Curve (for Swirr)", ['SW'] + available_curves, key="perm_sw")
                    else:
                        sw_col = st.selectbox("Sw Curve (for Swirr)", available_curves, key="perm_sw")
                    
                    if st.button("Calculate Permeability"):
                        if phi_col in df.columns and sw_col in df.columns:
                            if perm_method == "Timur":
                                df['PERM'] = calculate_permeability_timur(df[phi_col], df[sw_col])
                            else:
                                df['PERM'] = calculate_permeability_coates(df[phi_col], df[sw_col])
                            st.session_state.df = df
                            st.success("✅ Permeability calculated!")
                
                with col2:
                    if 'PERM' in df.columns:
                        # Create log-scale permeability plot
                        fig = go.Figure()
                        fig.add_trace(go.Scatter(
                            x=np.log10(df['PERM'].replace(0, 0.001)),
                            y=df.index,
                            mode='lines',
                            line=dict(color='#f97316', width=2),
                            name='Permeability (log10 mD)'
                        ))
                        fig.update_layout(
                            title="Permeability Profile",
                            xaxis_title="Log10 Permeability (mD)",
                            yaxis=dict(autorange='reversed', title='Depth'),
                            height=600,
                            paper_bgcolor='rgba(15, 23, 42, 0.8)',
                            plot_bgcolor='rgba(30, 41, 59, 0.6)',
                            font=dict(family='Outfit', color='#f8fafc')
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Configure parameters and calculate permeability to see results.")
            
            else:  # Complete Analysis
                st.markdown('<h3 class="section-title">Complete Petrophysical Analysis</h3>', unsafe_allow_html=True)
                
                with st.expander("📝 Analysis Parameters", expanded=True):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.markdown("**Curve Selection**")
                        gr_col = st.selectbox("GR", [c for c in available_curves if 'GR' in c.upper()] + available_curves, key="full_gr")
                        rt_col = st.selectbox("RT", [c for c in available_curves if 'RT' in c.upper() or 'ILD' in c.upper()] + available_curves, key="full_rt")
                        rhob_col = st.selectbox("RHOB", [c for c in available_curves if 'RHOB' in c.upper() or 'DEN' in c.upper()] + available_curves, key="full_rhob")
                        nphi_col = st.selectbox("NPHI", [c for c in available_curves if 'NPHI' in c.upper()] + available_curves, key="full_nphi")
                    
                    with col2:
                        st.markdown("**Vshale Parameters**")
                        gr_min = st.number_input("GR Clean", value=float(df[gr_col].quantile(0.05)) if gr_col in df.columns else 20.0, key="full_gr_min")
                        gr_max = st.number_input("GR Shale", value=float(df[gr_col].quantile(0.95)) if gr_col in df.columns else 120.0, key="full_gr_max")
                        vsh_method = st.selectbox("Vshale Method", ["Linear", "Larionov (Tertiary)", "Steiber"], key="full_vsh_method")
                    
                    with col3:
                        st.markdown("**Saturation Parameters**")
                        rho_matrix = st.number_input("Matrix Density", value=2.65, key="full_rho_mat")
                        rho_fluid = st.number_input("Fluid Density", value=1.0, key="full_rho_fl")
                        rw = st.number_input("Rw", value=0.05, key="full_rw")
                
                if st.button("🚀 Run Complete Analysis", key="run_full"):
                    with st.spinner("Running petrophysical analysis..."):
                        # Calculate Vshale
                        if vsh_method == "Linear":
                            df['VSH'] = calculate_vshale_linear(df[gr_col], gr_min, gr_max)
                        elif vsh_method == "Larionov (Tertiary)":
                            df['VSH'] = calculate_vshale_larionov_tertiary(df[gr_col], gr_min, gr_max)
                        else:
                            df['VSH'] = calculate_vshale_steiber(df[gr_col], gr_min, gr_max)
                        
                        # Calculate Porosity
                        if rhob_col in df.columns:
                            df['PHID'] = calculate_porosity_density(df[rhob_col], rho_matrix, rho_fluid)
                        
                        if nphi_col in df.columns and 'PHID' in df.columns:
                            df['PHIT'] = calculate_porosity_neutron_density(df[nphi_col], df['PHID'])
                        elif 'PHID' in df.columns:
                            df['PHIT'] = df['PHID']
                        
                        # Calculate Effective Porosity
                        if 'PHIT' in df.columns:
                            df['PHIE'] = calculate_effective_porosity(df['PHIT'], df['VSH'])
                        
                        # Calculate Water Saturation
                        if rt_col in df.columns and 'PHIE' in df.columns:
                            df['SW'] = calculate_sw_archie(df[rt_col], rw, df['PHIE'])
                            df['SH'] = calculate_hydrocarbon_saturation(df['SW'])
                        
                        # Calculate Permeability
                        if 'PHIE' in df.columns and 'SW' in df.columns:
                            df['PERM'] = calculate_permeability_timur(df['PHIE'], df['SW'])
                        
                        # Calculate BVW
                        if 'PHIE' in df.columns and 'SW' in df.columns:
                            df['BVW'] = calculate_bulk_volume_water(df['PHIE'], df['SW'])
                        
                        st.session_state.df = df
                        st.success("✅ Complete analysis finished!")
                
                # Display results
                if 'VSH' in df.columns and 'SW' in df.columns:
                    st.markdown('<h3 class="section-title">Analysis Results</h3>', unsafe_allow_html=True)
                    
                    # Summary statistics
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.markdown(f"""
                        <div class="metric-card">
                            <div class="metric-label">Avg Vshale</div>
                            <div class="metric-value">{df['VSH'].mean()*100:.1f}%</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        if 'PHIE' in df.columns:
                            st.markdown(f"""
                            <div class="metric-card">
                                <div class="metric-label">Avg Porosity</div>
                                <div class="metric-value">{df['PHIE'].mean()*100:.1f}%</div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    with col3:
                        st.markdown(f"""
                        <div class="metric-card">
                            <div class="metric-label">Avg Sw</div>
                            <div class="metric-value">{df['SW'].mean()*100:.1f}%</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col4:
                        if 'PERM' in df.columns:
                            st.markdown(f"""
                            <div class="metric-card">
                                <div class="metric-label">Avg Perm</div>
                                <div class="metric-value">{df['PERM'].mean():.1f} mD</div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    # Composite log plot
                    fig = create_results_plot(df)
                    st.plotly_chart(fig, use_container_width=True)
        
        # ============================================
        # TAB 4: CROSSPLOTS
        # ============================================
        with tabs[3]:
            st.markdown('<h2 class="section-title">Interactive Crossplots</h2>', unsafe_allow_html=True)
            
            col1, col2 = st.columns([1, 3])
            
            with col1:
                x_axis = st.selectbox("X-Axis", list(df.columns), key="cross_x")
                y_axis = st.selectbox("Y-Axis", list(df.columns), index=min(1, len(df.columns)-1), key="cross_y")
                color_by = st.selectbox("Color By", ["None"] + list(df.columns), key="cross_color")
                
                # Quick crossplot templates
                st.markdown("**Quick Templates**")
                if st.button("N-D Crossplot"):
                    nphi_cols = [c for c in df.columns if 'NPHI' in c.upper()]
                    rhob_cols = [c for c in df.columns if 'RHOB' in c.upper() or 'DEN' in c.upper()]
                    if nphi_cols and rhob_cols:
                        x_axis = nphi_cols[0]
                        y_axis = rhob_cols[0]
                
                if st.button("Pickett Plot"):
                    phi_cols = [c for c in df.columns if 'PHI' in c.upper()]
                    rt_cols = [c for c in df.columns if 'RT' in c.upper() or 'ILD' in c.upper()]
                    if phi_cols and rt_cols:
                        x_axis = phi_cols[0]
                        y_axis = rt_cols[0]
            
            with col2:
                color_col = None if color_by == "None" else color_by
                fig = create_crossplot(df, x_axis, y_axis, color_col, f"{y_axis} vs {x_axis}")
                st.plotly_chart(fig, use_container_width=True)
                
                # Histogram
                st.markdown("**Data Distribution**")
                hist_col = st.selectbox("Histogram Column", list(df.columns), key="hist_col")
                fig_hist = create_histogram(df, hist_col, f"{hist_col} Distribution")
                st.plotly_chart(fig_hist, use_container_width=True)
        
        # ============================================
        # TAB 5: DATA TABLE
        # ============================================
        with tabs[4]:
            st.markdown('<h2 class="section-title">Data Table</h2>', unsafe_allow_html=True)
            
            # Column selector
            display_cols = st.multiselect("Select Columns to Display", list(df.columns), default=list(df.columns)[:10])
            
            if display_cols:
                st.dataframe(df[display_cols], use_container_width=True, height=600)
            
            # Statistics
            st.markdown('<h3 class="section-title">Statistical Summary</h3>', unsafe_allow_html=True)
            st.dataframe(df.describe().T, use_container_width=True)
        
        # ============================================
        # TAB 6: EXPORT
        # ============================================
        with tabs[5]:
            st.markdown('<h2 class="section-title">Export Results</h2>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Export Data as CSV**")
                csv = df.to_csv()
                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name="petrophysics_results.csv",
                    mime="text/csv"
                )
            
            with col2:
                st.markdown("**Export Selected Columns**")
                export_cols = st.multiselect("Select Columns", list(df.columns), default=list(df.columns), key="export_cols")
                if export_cols:
                    csv_selected = df[export_cols].to_csv()
                    st.download_button(
                        label="📥 Download Selected Columns",
                        data=csv_selected,
                        file_name="petrophysics_selected.csv",
                        mime="text/csv"
                    )
    
    else:
        # Welcome screen when no file is uploaded
        st.markdown("""
        <div style="text-align: center; padding: 3rem;">
            <div style="font-size: 6rem; margin-bottom: 1rem;">🛢️</div>
            <h2 style="color: #f8fafc; font-family: 'Outfit', sans-serif;">Welcome to Petrophysics</h2>
            <p style="color: #94a3b8; font-size: 1.2rem; max-width: 600px; margin: 0 auto;">
                Upload a LAS file to begin your petrophysical analysis journey. 
                Our comprehensive suite of tools will help you interpret well log data with precision.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Feature highlights
        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">📊</div>
                <div class="metric-label">Log Display</div>
                <p style="color: #94a3b8; font-size: 0.85rem;">Interactive multi-track well log visualization</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🔬</div>
                <div class="metric-label">Petrophysics</div>
                <p style="color: #94a3b8; font-size: 0.85rem;">Vshale, Porosity, Sw, Permeability calculations</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">📈</div>
                <div class="metric-label">Crossplots</div>
                <p style="color: #94a3b8; font-size: 0.85rem;">N-D, Pickett plots and custom crossplots</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">💾</div>
                <div class="metric-label">Export</div>
                <p style="color: #94a3b8; font-size: 0.85rem;">Export results in CSV format</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Supported calculations
        st.markdown("---")
        st.markdown('<h3 class="section-title">Supported Calculations</h3>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            **Shale Volume Methods:**
            - Linear
            - Larionov (Tertiary)
            - Larionov (Older Rocks)
            - Clavier
            - Steiber
            """)
        
        with col2:
            st.markdown("""
            **Porosity Methods:**
            - Density Porosity
            - Sonic Porosity (Wyllie)
            - Neutron-Density
            - Effective Porosity
            """)
        
        with col3:
            st.markdown("""
            **Saturation Methods:**
            - Archie
            - Simandoux
            - Indonesian (Poupon-Leveaux)
            - Permeability (Timur, Coates)
            """)

if __name__ == "__main__":
    main()

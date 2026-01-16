# 🛢️ PetroPhysics

Advanced Petrophysical Analysis Software for Well Log Interpretation
Vibe Coded by: Yogi Pamadya

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red)

## Features

### 📊 Log Display
- Interactive multi-track well log visualization
- Customizable track configuration
- Zoom and pan capabilities
- Depth-based navigation

### 🔬 Petrophysical Calculations

**Shale Volume (Vshale):**
- Linear method
- Larionov (Tertiary rocks)
- Larionov (Older rocks)
- Clavier equation
- Steiber equation

**Porosity:**
- Density porosity
- Sonic porosity (Wyllie Time Average)
- Neutron-Density crossplot
- Effective porosity

**Water Saturation:**
- Archie equation
- Simandoux equation
- Indonesian (Poupon-Leveaux) equation

**Permeability:**
- Timur equation
- Coates equation

### 📈 Crossplots
- Custom X-Y crossplots
- Color-coded by third variable
- Neutron-Density template
- Pickett plot template
- Data distribution histograms

### 💾 Export
- CSV export of all data
- Selective column export

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run main.py
```

## Usage

1. **Upload LAS File**: Use the sidebar to upload your LAS file
2. **View Well Info**: Check well header information and available curves
3. **Display Logs**: Configure track display with your preferred curves
4. **Run Analysis**: 
   - Individual calculations (Vshale, Porosity, Sw, Permeability)
   - Complete analysis workflow
5. **Create Crossplots**: Analyze data relationships
6. **Export Results**: Download calculated data as CSV

## Input Requirements

- **File Format**: LAS 2.0 or 3.0 format
- **Common Curves**:
  - GR (Gamma Ray) - for shale volume
  - RHOB (Bulk Density) - for density porosity
  - NPHI (Neutron Porosity) - for N-D porosity
  - RT/ILD/LLD (Deep Resistivity) - for saturation
  - DT (Sonic) - for sonic porosity

## Calculation Formulas

### Shale Volume (Linear)
```
Vshale = (GR - GRclean) / (GRshale - GRclean)
```

### Density Porosity
```
PHID = (ρmatrix - ρbulk) / (ρmatrix - ρfluid)
```

### Archie Water Saturation
```
Sw = [(a × Rw) / (Rt × Φ^m)]^(1/n)
```

### Timur Permeability
```
K = 0.136 × Φ^4.4 / Swirr^2
```

## Screenshots

The application features a modern dark theme with:
- Orange accent colors
- Interactive Plotly charts
- Responsive layout
- Professional typography

## License

MIT License - Free for personal and commercial use

## Support

For issues or feature requests, please open an issue on GitHub.

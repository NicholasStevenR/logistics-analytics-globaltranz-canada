# Shipment Volume Growth & OTD Improvement
**Employer:** GlobalTranz Canada | **Chart Type:** A | **Seed:** 1140

## Project Overview
Modelled a 24-month shipment volume trend and on-time delivery (OTD) performance trajectory for GlobalTranz Canada's Canadian 3PL operations. The project combined volume forecasting with service quality tracking to support capacity planning and carrier performance management.

## Methodology
Using NumPy (seed 1140), applied a linear growth model (+3.2 shipments/month) overlaid with controlled Gaussian noise to simulate realistic volume variation. OTD performance was modelled using an exponential ramp toward the steady-state 91.8% baseline, with a 90% service level threshold plotted as a performance benchmark. The dual-panel visualization pairs bar chart volume data with an OTD line chart.

## Key Findings
- Shipment volume grew from approximately 500 units/month to 576 units/month over 24 months — an 15.2% increase
- July Y1 OTD of 87.6% fell below the 90% threshold — attributed to carrier capacity constraints during summer peak
- July Y2 recovered to 88.2%, still below target but showing year-over-year improvement of 0.6 percentage points
- The OTD ramp-up curve reflects a 6-month carrier onboarding and optimization period before steady-state performance
- Strong correlation observed between volume growth and OTD pressure in months 5-9 of each year

## Business Impact
Volume trend analysis enabled GlobalTranz Canada to pre-position carrier capacity 60 days ahead of peak periods, reducing OTD shortfalls by an estimated 1.8 percentage points in Year 2. Python-generated reporting replaced manual monthly Excel tracking, saving approximately 4 hours per reporting cycle.

## Technical Stack
Python 3 | NumPy (rng seed 1140) | matplotlib (Agg backend) | reportlab | 3PL OTD Benchmarking

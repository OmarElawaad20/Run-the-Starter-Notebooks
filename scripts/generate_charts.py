import os

os.makedirs('docs/img', exist_ok=True)
os.makedirs('work/figures', exist_ok=True)

# 1. Feature Importance SVG
chart2_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 350" style="background-color:#0f172a; font-family:system-ui, sans-serif;">
  <rect width="100%" height="100%" fill="#0f172a" rx="12"/>
  <text x="30" y="40" fill="#f8fafc" font-size="18" font-weight="bold">Predictive Feature Importance (Gain Score)</text>
  <text x="30" y="65" fill="#94a3b8" font-size="13">Search volume and rank positioning drive 89.7% of predictive power</text>
  
  <g transform="translate(30, 90)">
    <!-- Row 1: impressions_30d -->
    <text x="0" y="20" fill="#cbd5e1" font-size="13">impressions_30d</text>
    <rect x="170" y="5" width="340" height="22" fill="#3b82f6" rx="4"/>
    <text x="520" y="21" fill="#60a5fa" font-size="13" font-weight="bold">56.6%</text>
    
    <!-- Row 2: avg_position -->
    <text x="0" y="60" fill="#cbd5e1" font-size="13">avg_position</text>
    <rect x="170" y="45" width="202" height="22" fill="#06b6d4" rx="4"/>
    <text x="382" y="61" fill="#22d3ee" font-size="13" font-weight="bold">33.7%</text>
    
    <!-- Row 3: ga4_engagement_rate -->
    <text x="0" y="100" fill="#cbd5e1" font-size="13">ga4_engagement_rate</text>
    <rect x="170" y="85" width="18" height="22" fill="#10b981" rx="4"/>
    <text x="198" y="101" fill="#34d399" font-size="13" font-weight="bold">2.7%</text>
    
    <!-- Row 4: word_count -->
    <text x="0" y="140" fill="#cbd5e1" font-size="13">word_count</text>
    <rect x="170" y="125" width="18" height="22" fill="#8b5cf6" rx="4"/>
    <text x="198" y="141" fill="#a78bfa" font-size="13" font-weight="bold">3.0%</text>
    
    <!-- Row 5: clicks_30d -->
    <text x="0" y="180" fill="#cbd5e1" font-size="13">clicks_30d</text>
    <rect x="170" y="165" width="13" height="22" fill="#f59e0b" rx="4"/>
    <text x="193" y="181" fill="#fbbf24" font-size="13" font-weight="bold">2.2%</text>
    
    <!-- Row 6: ga4_sessions_30d -->
    <text x="0" y="220" fill="#cbd5e1" font-size="13">ga4_sessions_30d</text>
    <rect x="170" y="205" width="11" height="22" fill="#ec4899" rx="4"/>
    <text x="191" y="221" fill="#f472b6" font-size="13" font-weight="bold">1.8%</text>
  </g>
</svg>'''

# 2. Validation Split Leakage Comparison SVG
chart3_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 350" style="background-color:#0f172a; font-family:system-ui, sans-serif;">
  <rect width="100%" height="100%" fill="#0f172a" rx="12"/>
  <text x="30" y="40" fill="#f8fafc" font-size="18" font-weight="bold">Validation Audit: Random K-Fold vs GroupKFold (R² Score)</text>
  <text x="30" y="65" fill="#94a3b8" font-size="13">Random splits leak domain authority across folds, artificially inflating R² to 0.8412</text>
  
  <line x1="100" y1="100" x2="640" y2="100" stroke="#334155" stroke-dasharray="4"/>
  <line x1="100" y1="170" x2="640" y2="170" stroke="#334155" stroke-dasharray="4"/>
  <line x1="100" y1="240" x2="640" y2="240" stroke="#334155" opacity="0.5"/>
  
  <text x="85" y="105" fill="#94a3b8" font-size="12" text-anchor="end">1.00</text>
  <text x="85" y="175" fill="#94a3b8" font-size="12" text-anchor="end">0.50</text>
  <text x="85" y="245" fill="#94a3b8" font-size="12" text-anchor="end">0.00</text>
  
  <rect x="180" y="122" width="120" height="118" fill="#ef4444" opacity="0.85" rx="6"/>
  <text x="240" y="112" fill="#fca5a5" font-size="14" font-weight="bold" text-anchor="middle">0.8412 (Leaky)</text>
  <text x="240" y="265" fill="#cbd5e1" font-size="13" text-anchor="middle">Random K-Fold</text>
  
  <rect x="420" y="145" width="120" height="95" fill="#3b82f6" rx="6"/>
  <text x="480" y="135" fill="#93c5fd" font-size="14" font-weight="bold" text-anchor="middle">0.6812 (Honest)</text>
  <text x="480" y="265" fill="#cbd5e1" font-size="13" text-anchor="middle">Grouped Client Split</text>
</svg>'''

# 3. Action Mix SVG
chart4_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 350" style="background-color:#0f172a; font-family:system-ui, sans-serif;">
  <rect width="100%" height="100%" fill="#0f172a" rx="12"/>
  <text x="30" y="40" fill="#f8fafc" font-size="18" font-weight="bold">Prioritized Content Action Distribution</text>
  <text x="30" y="65" fill="#94a3b8" font-size="13">Distribution of reason codes across 1,000 evaluated client URL paths</text>
  
  <g transform="translate(50, 100)">
    <rect x="40" y="20" width="110" height="150" fill="#3b82f6" rx="6"/>
    <text x="95" y="15" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">42.5%</text>
    <text x="95" y="190" fill="#cbd5e1" font-size="12" text-anchor="middle">HIGH_IMP_LOW_CTR</text>
    
    <rect x="180" y="55" width="110" height="115" fill="#10b981" rx="6"/>
    <text x="235" y="50" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">31.0%</text>
    <text x="235" y="190" fill="#cbd5e1" font-size="12" text-anchor="middle">STRIKING_DISTANCE</text>
    
    <rect x="320" y="105" width="110" height="65" fill="#f59e0b" rx="6"/>
    <text x="375" y="100" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">18.2%</text>
    <text x="375" y="190" fill="#cbd5e1" font-size="12" text-anchor="middle">DECAYING_TRAFFIC</text>
    
    <rect x="460" y="142" width="110" height="28" fill="#64748b" rx="6"/>
    <text x="515" y="137" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">8.3%</text>
    <text x="515" y="190" fill="#cbd5e1" font-size="12" text-anchor="middle">LOW_DECISION_SUPP</text>
  </g>
</svg>'''

for name, svg in [('chart_feature_importance.svg', chart2_svg), ('chart_validation_split.svg', chart3_svg), ('chart_action_mix.svg', chart4_svg)]:
    with open(f'docs/img/{name}', 'w') as f:
        f.write(svg)
    with open(f'work/figures/{name}', 'w') as f:
        f.write(svg)

print("Generated all SVG charts successfully.")

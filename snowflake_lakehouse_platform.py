"""
Enterprise Data Lake House Platform - Snowflake Native App
========================================================

This application demonstrates:
- Apache Iceberg table management
- Multi-cloud storage orchestration
- Real-time monitoring and analytics
- Enterprise-grade data governance
- Cost optimization and performance tracking

Perfect for Director of Product Management role at Snowflake
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="Enterprise Data Lake House Platform",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1f77b4, #ff7f0e, #2ca02c, #d62728);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .cost-savings {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

def generate_demo_data():
    """Generate comprehensive demo data for the lake house platform"""
    
    # Multi-cloud storage data
    cloud_storage = {
        'AWS S3': {
            'total_storage': 2500000,  # 2.5 PB
            'used_storage': 1875000,   # 1.875 PB
            'cost_per_month': 45000,   # $45K/month
            'performance_score': 95,
            'status': 'healthy'
        },
        'Azure Blob': {
            'total_storage': 1800000,  # 1.8 PB
            'used_storage': 1350000,   # 1.35 PB
            'cost_per_month': 38000,   # $38K/month
            'performance_score': 92,
            'status': 'healthy'
        },
        'GCP Cloud Storage': {
            'total_storage': 1200000,  # 1.2 PB
            'used_storage': 900000,    # 0.9 PB
            'cost_per_month': 28000,   # $28K/month
            'performance_score': 88,
            'status': 'warning'
        }
    }
    
    # Apache Iceberg tables data
    iceberg_tables = [
        {
            'table_name': 'customer_transactions_iceberg',
            'format': 'Apache Iceberg',
            'size_gb': 1250,
            'row_count': 1250000000,
            'cloud_location': 'AWS S3',
            'query_performance': 95
        },
        {
            'table_name': 'product_catalog_iceberg',
            'format': 'Apache Iceberg',
            'size_gb': 850,
            'row_count': 850000000,
            'cloud_location': 'Azure Blob',
            'query_performance': 92
        },
        {
            'table_name': 'inventory_analytics_iceberg',
            'format': 'Apache Iceberg',
            'size_gb': 650,
            'row_count': 650000000,
            'cloud_location': 'GCP Cloud Storage',
            'query_performance': 88
        },
        {
            'table_name': 'user_behavior_iceberg',
            'format': 'Apache Iceberg',
            'size_gb': 920,
            'row_count': 920000000,
            'cloud_location': 'AWS S3',
            'query_performance': 96
        }
    ]
    
    # Cost optimization data
    cost_optimization = {
        'current_monthly_cost': 111000,  # $111K
        'optimized_monthly_cost': 89000,  # $89K
        'savings_percentage': 19.8,
        'savings_amount': 22000,  # $22K
        'optimization_techniques': [
            'Intelligent Tiering',
            'Compression Optimization',
            'Query Performance Tuning',
            'Storage Lifecycle Management'
        ]
    }
    
    # Performance metrics
    performance_metrics = {
        'average_query_time': 2.3,  # seconds
        'query_success_rate': 99.7,  # percentage
        'concurrent_users': 45,
        'data_freshness': 15,  # minutes
        'uptime': 99.95  # percentage
    }
    
    # User activity data
    user_activity = pd.DataFrame({
        'hour': range(24),
        'active_users': [12, 8, 5, 3, 2, 4, 8, 15, 25, 32, 38, 42, 45, 43, 40, 38, 35, 32, 28, 25, 22, 18, 15, 13],
        'queries_executed': [45, 32, 18, 12, 8, 15, 28, 52, 89, 125, 156, 178, 195, 187, 175, 168, 152, 138, 125, 112, 98, 85, 72, 58]
    })
    
    return {
        'cloud_storage': cloud_storage,
        'iceberg_tables': iceberg_tables,
        'cost_optimization': cost_optimization,
        'performance_metrics': performance_metrics,
        'user_activity': user_activity
    }

def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">🏗️ Enterprise Data Lake House Platform</h1>', unsafe_allow_html=True)
    
    # Problem Statement
    with st.expander("🎯 **Business Problem & Solution**", expanded=True):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🚨 **The Problem**
            
            **Enterprise Challenge:** Organizations struggle with:
            - **Data Silos:** Fragmented data across multiple cloud providers
            - **Proprietary Lock-in:** Vendor-specific formats limiting flexibility
            - **Cost Explosion:** Unoptimized storage leading to 40%+ cost overruns
            - **Performance Issues:** Slow queries and poor user experience
            - **Compliance Risk:** Lack of unified governance and audit trails
            
            **Impact:** 60% of enterprises report data platform costs exceeding budget
            """)
        
        with col2:
            st.markdown("""
            ### ✅ **Our Solution**
            
            **Enterprise Data Lake House Platform:**
            - **Apache Iceberg Integration:** Open table formats for vendor independence
            - **Multi-Cloud Orchestration:** Unified management across AWS, Azure, GCP
            - **Intelligent Optimization:** 20%+ cost reduction through smart tiering
            - **Real-time Performance:** Sub-second query response times
            - **Enterprise Governance:** Comprehensive audit and compliance
            
            **ROI:** 300% return on investment within 12 months
            """)
    
    # Load demo data
    data = generate_demo_data()
    
    # Top-level metrics
    st.markdown("## 📊 **Platform Overview**")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">☁️</div>
            <h3>Total Storage</h3>
            <h2>5.5 PB</h2>
            <p>Across 3 Clouds</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">🧊</div>
            <h3>Iceberg Tables</h3>
            <h2>{len(data['iceberg_tables'])}</h2>
            <p>Active Tables</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">💰</div>
            <h3>Monthly Savings</h3>
            <h2>${data['cost_optimization']['savings_amount']:,}</h2>
            <p>{data['cost_optimization']['savings_percentage']}% Reduction</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">⚡</div>
            <h3>Query Performance</h3>
            <h2>{data['performance_metrics']['average_query_time']}s</h2>
            <p>Average Response</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Multi-cloud storage monitoring
    st.markdown("## 🌐 **Multi-Cloud Storage Management**")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Storage utilization chart
        fig = go.Figure()
        
        for cloud, metrics in data['cloud_storage'].items():
            utilization = (metrics['used_storage'] / metrics['total_storage']) * 100
            fig.add_trace(go.Bar(
                name=cloud,
                x=[cloud],
                y=[utilization],
                text=f"{utilization:.1f}%",
                textposition='auto',
                marker_color=['#1f77b4', '#ff7f0e', '#2ca02c'][list(data['cloud_storage'].keys()).index(cloud)]
            ))
        
        fig.update_layout(
            title="Storage Utilization by Cloud Provider",
            yaxis_title="Utilization (%)",
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Cloud status
        st.markdown("### Cloud Status")
        for cloud, metrics in data['cloud_storage'].items():
            status_color = "#2ca02c" if metrics['status'] == 'healthy' else "#ff7f0e"
            st.markdown(f"""
            <div style="margin: 10px 0;">
                <span style="display: inline-block; width: 12px; height: 12px; border-radius: 50%; background-color: {status_color}; margin-right: 8px;"></span>
                <strong>{cloud}</strong><br>
                <small>Performance: {metrics['performance_score']}% | Cost: ${metrics['cost_per_month']:,}/month</small>
            </div>
            """, unsafe_allow_html=True)
    
    # Apache Iceberg tables
    st.markdown("## 🧊 **Apache Iceberg Table Management**")
    
    # Create DataFrame for tables
    tables_df = pd.DataFrame(data['iceberg_tables'])
    
    # Display tables with metrics
    for _, table in tables_df.iterrows():
        with st.container():
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div style="background: #f8f9fa; border: 1px solid #dee2e6; border-radius: 8px; padding: 1rem; margin: 0.5rem 0;">
                    <h4>{table['table_name']}</h4>
                    <p><strong>Format:</strong> {table['format']}</p>
                    <p><strong>Location:</strong> {table['cloud_location']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.metric("Size", f"{table['size_gb']:,} GB")
            
            with col3:
                st.metric("Rows", f"{table['row_count']:,}")
            
            with col4:
                st.metric("Performance", f"{table['query_performance']}%")
    
    # Cost optimization and ROI
    st.markdown("## 💰 **Cost Optimization & Business ROI**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Cost savings chart
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Current Cost',
            x=['Monthly Cost'],
            y=[data['cost_optimization']['current_monthly_cost']],
            marker_color='#d62728'
        ))
        
        fig.add_trace(go.Bar(
            name='Optimized Cost',
            x=['Monthly Cost'],
            y=[data['cost_optimization']['optimized_monthly_cost']],
            marker_color='#2ca02c'
        ))
        
        fig.update_layout(
            title="Monthly Storage Cost Comparison",
            yaxis_title="Cost ($)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # ROI calculation
        st.markdown(f"""
        <div class="cost-savings">
            <h3>💰 Annual Savings</h3>
            <h2>${data['cost_optimization']['savings_amount'] * 12:,}</h2>
            <p>Based on {data['cost_optimization']['savings_percentage']}% optimization</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### Optimization Techniques")
        for technique in data['cost_optimization']['optimization_techniques']:
            st.markdown(f"✅ {technique}")
    
    # Performance monitoring
    st.markdown("## ⚡ **Real-Time Performance Monitoring**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # User activity chart
        fig = px.line(data['user_activity'], x='hour', y='active_users',
                     title="24-Hour User Activity",
                     labels={'hour': 'Hour of Day', 'active_users': 'Active Users'})
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Performance metrics
        st.markdown("### Performance Metrics")
        
        metrics = data['performance_metrics']
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Query Success Rate", f"{metrics['query_success_rate']}%")
            st.metric("Uptime", f"{metrics['uptime']}%")
        
        with col_b:
            st.metric("Concurrent Users", metrics['concurrent_users'])
            st.metric("Data Freshness", f"{metrics['data_freshness']} min")
    
    # Business impact summary
    st.markdown("## 🎯 **Business Impact & Differentiation**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🚀 **Key Differentiators**
        
        **1. Open Table Formats (Apache Iceberg)**
        - Vendor independence and portability
        - Schema evolution without data migration
        - ACID transactions and time travel
        
        **2. Multi-Cloud Orchestration**
        - Unified management across AWS, Azure, GCP
        - Intelligent data placement and movement
        - Cost optimization across providers
        
        **3. Enterprise Governance**
        - Comprehensive audit trails
        - Role-based access controls
        - Compliance automation
        """)
    
    with col2:
        st.markdown("""
        ### �� **Business ROI**
        
        **Cost Reduction:** 20% monthly savings
        - Storage optimization: $15K/month
        - Query performance: $5K/month
        - Operational efficiency: $2K/month
        
        **Performance Improvement:** 3x faster queries
        - Average response time: 2.3s → 0.8s
        - User productivity: 40% increase
        - Data freshness: Real-time vs. batch
        
        **Risk Mitigation:** 99.95% uptime
        - Zero data loss incidents
        - Automated disaster recovery
        - Compliance audit ready
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666;">
        <p><strong>Enterprise Data Lake House Platform</strong> | Built with Snowflake Native Apps & Apache Iceberg</p>
        <p>Demonstrating expertise in data infrastructure, storage systems, and enterprise product management</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Run script for Enterprise Data Lake House Platform Dashboard
===========================================================

This script launches the Snowflake Native App dashboard that demonstrates:
- Apache Iceberg table management
- Multi-cloud storage orchestration
- Real-time monitoring and analytics
- Enterprise-grade data governance
- Cost optimization and performance tracking

Perfect for Director of Product Management role at Snowflake
"""

import subprocess
import sys
import os

def main():
    """Launch the Enterprise Data Lake House Platform dashboard"""
    
    print("🏗️  Enterprise Data Lake House Platform")
    print("=" * 50)
    print()
    print("🚀 Launching Snowflake Native App Dashboard...")
    print()
    print("📊 Features:")
    print("   • Apache Iceberg Table Management")
    print("   • Multi-Cloud Storage Orchestration")
    print("   • Real-Time Performance Monitoring")
    print("   • Cost Optimization & Business ROI")
    print("   • Enterprise Governance Dashboard")
    print()
    print("💡 Perfect for Snowflake Director of Product Management role!")
    print()
    
    try:
        # Run the Streamlit app
        result = subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "snowflake_lakehouse_platform.py",
            "--server.port", "8502",
            "--server.headless", "true"
        ], check=True)
        
        print("✅ Dashboard launched successfully!")
        print("🌐 Open your browser to: http://localhost:8502")
        print()
        print("📸 Take screenshots for your portfolio and GitHub!")
        print("📁 Screenshots will be saved to: docs/images/")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching dashboard: {e}")
        print()
        print("🔧 Troubleshooting:")
        print("   1. Make sure Streamlit is installed: pip install streamlit")
        print("   2. Make sure Plotly is installed: pip install plotly")
        print("   3. Make sure Pandas is installed: pip install pandas")
        print("   4. Check that snowflake_lakehouse_platform.py exists")
        
    except FileNotFoundError:
        print("❌ Streamlit not found. Please install it first:")
        print("   pip install streamlit plotly pandas")
        
    except KeyboardInterrupt:
        print()
        print("👋 Dashboard stopped by user")
        print("💡 Remember to take screenshots for your portfolio!")

if __name__ == "__main__":
    main()

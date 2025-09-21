# streamlit_app.py
import streamlit as st
from virtual_bio_lab import run_virtual_experiment
import json

# Page config
st.set_page_config(
    page_title="Virtual Biology Lab",
    page_icon="🧬",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #2E86AB;
    text-align: center;
    margin-bottom: 2rem;
}
.info-box {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    margin: 1rem 0;
}
.result-section {
    background-color: #ffffff;
    padding: 1.5rem;
    border-radius: 0.5rem;
    border: 1px solid #e0e0e0;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🧬 Virtual Biology Lab</h1>', unsafe_allow_html=True)

# Project description
with st.container():
    st.markdown("""
    <div class="info-box">
    <h3>🔬 About This Project</h3>
    <p>This Virtual Biology Lab uses AI agents to simulate biological experiments. Instead of spending weeks in a real lab, 
    you can get realistic experimental results in minutes!</p>
    
    <h4>How it works:</h4>
    <ul>
    <li><strong>Protocol Reader:</strong> Analyzes your experiment description</li>
    <li><strong>Virtual Experimenter:</strong> Simulates realistic biological data</li>
    <li><strong>Data Collector:</strong> Organizes the experimental data</li>
    <li><strong>Data Analyst:</strong> Performs statistical analysis and creates visualizations</li>
    <li><strong>Report Writer:</strong> Generates a comprehensive scientific report</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# Example experiments
with st.expander("📋 Example Experiments (Click to expand)"):
    examples = [
        "Test the effect of caffeine on yeast cell growth at concentrations 0, 1, 5, 10 mM over 12 hours",
        "Compare HeLa cell viability when treated with compound ABC-456 at 10, 50, 100 μM for 24 hours using MTT assay",
        "Determine optimal pH for lysozyme enzyme activity testing pH 4, 5, 6, 7, 8, 9 using turbidity assay",
        "Optimize PCR conditions for 500bp gene amplification testing annealing temperatures 55, 60, 65°C",
        "Monitor E. coli growth in LB media vs minimal media measuring OD600 every 2 hours for 24 hours"
    ]
    
    for i, example in enumerate(examples, 1):
        if st.button(f"Use Example {i}", key=f"example_{i}"):
            st.session_state.experiment_text = example
    
    for example in examples:
        st.write(f"• {example}")

# Main experiment form
st.markdown("### 🧪 Design Your Experiment")

# Initialize session state
if 'experiment_text' not in st.session_state:
    st.session_state.experiment_text = ""

# Text area with session state
experiment_desc = st.text_area(
    "Describe your biological experiment:",
    value=st.session_state.experiment_text,
    height=100,
    placeholder="Example: Test antibiotic resistance in E. coli bacteria..."
)

# Update session state
st.session_state.experiment_text = experiment_desc

# Run experiment button
if st.button("🚀 Run Virtual Experiment", type="primary"):
    if experiment_desc.strip():
        with st.spinner("🔬 Running your virtual experiment... This may take 2-3 minutes"):
            try:
                # Progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                status_text.text("Starting virtual lab...")
                progress_bar.progress(20)
                
                # Run experiment
                results = run_virtual_experiment(experiment_desc)
                
                progress_bar.progress(100)
                status_text.text("Experiment completed!")
                
                # Extract readable content from results
                if results["status"] == "success":
                    st.success("✅ Experiment completed successfully!")
                    
                    # Extract the final report from the raw results
                    crew_output = results["results"]
                    
                    # Get the final report (last task output)
                    if hasattr(crew_output, 'raw') and crew_output.raw:
                        final_report = crew_output.raw
                    elif hasattr(crew_output, 'tasks_output') and crew_output.tasks_output:
                        final_report = crew_output.tasks_output[-1].raw  # Last agent (Report Writer)
                    else:
                        final_report = str(crew_output)
                    
                    # Display results in sections
                    st.markdown("---")
                    st.markdown("## 📊 Experimental Results")
                    
                    # Clean and display the report
                    if "**Experiment Report:" in final_report:
                        # Extract just the report content
                        report_start = final_report.find("**Experiment Report:")
                        clean_report = final_report[report_start:]
                        
                        # Remove any trailing technical content
                        if "I hope this comprehensive report" in clean_report:
                            clean_report = clean_report.split("I hope this comprehensive report")[0]
                        
                        st.markdown(clean_report)
                    else:
                        st.markdown(final_report)
                    
                    # Show individual agent outputs in expandable sections
                    st.markdown("---")
                    st.markdown("## 🤖 Agent Outputs")
                    
                    if hasattr(crew_output, 'tasks_output'):
                        agent_names = ["Protocol Reader", "Virtual Experimenter", "Data Collector", "Data Analyst", "Report Writer"]
                        
                        for i, task_output in enumerate(crew_output.tasks_output):
                            agent_name = agent_names[i] if i < len(agent_names) else f"Agent {i+1}"
                            
                            with st.expander(f"🔍 {agent_name} Output"):
                                st.text_area(
                                    f"{agent_name} Results:",
                                    value=task_output.raw,
                                    height=200,
                                    key=f"agent_output_{i}"
                                )
                    
                    # Experiment metadata
                    with st.expander("📋 Experiment Metadata"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write(f"**Timestamp:** {results['timestamp']}")
                            st.write(f"**Status:** {results['status']}")
                        with col2:
                            st.write(f"**Experiment:** {results['experiment'][:100]}...")
                
                else:
                    st.error(f"❌ Experiment failed: {results.get('error', 'Unknown error')}")
                    
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
    else:
        st.warning("⚠️ Please describe your experiment first!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; margin-top: 2rem;">
<p>🧬 Virtual Biology Lab - Powered by AI Agents<br>
Built with CrewAI, Mistral LLM, and Streamlit</p>
</div>
""", unsafe_allow_html=True)

import streamlit as st
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Vakeel | Legal Intelligence",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "selected_page" not in st.session_state:
    st.session_state.selected_page = "Overview"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --navy: #101B2D;
    --navy-light: #182840;
    --gold: #D9B56D;
    --gold-light: #F0D9A5;
    --background: #F5F6F8;
    --text: #182338;
    --muted: #778397;
    --border: #E6E9EF;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--background);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: var(--navy);
    border-right: 1px solid #26354A;
}

[data-testid="stSidebar"] * {
    color: #E8EDF5;
}

[data-testid="stSidebar"] .stRadio label {
    padding: 11px 13px;
    border-radius: 9px;
    font-weight: 500;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background: #22344B;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #AAB6C7;
}

.block-container {
    padding-top: 2.1rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: var(--text);
    font-weight: 700;
}

h1 {
    letter-spacing: -1.5px;
}

p, li {
    color: #657286;
}

.hero {
    background: linear-gradient(120deg, #101B2D 0%, #203652 100%);
    border: 1px solid #30445E;
    border-radius: 19px;
    padding: 34px 36px;
    margin: 12px 0 26px 0;
    color: white;
    position: relative;
    overflow: hidden;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    color: #FFFFFF;
    font-size: 37px;
    margin: 8px 0;
    letter-spacing: -0.5px;
}

.hero p {
    color: #C3CDDA;
    font-size: 15px;
    max-width: 600px;
}

.hero-label {
    color: var(--gold-light);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-symbol {
    font-size: 74px;
    text-align: center;
    color: var(--gold);
}

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 20px;
    min-height: 132px;
    box-shadow: 0 3px 12px rgba(18, 34, 55, 0.035);
}

.metric-label {
    font-size: 12px;
    font-weight: 600;
    color: var(--muted);
    letter-spacing: 0.4px;
}

.metric-value {
    color: var(--text);
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-icon {
    font-size: 22px;
}

.section-heading {
    font-size: 20px;
    font-weight: 700;
    color: var(--text);
    margin: 26px 0 14px 0;
}

.contract-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 19px;
    margin-bottom: 12px;
}

.contract-name {
    color: var(--text);
    font-size: 15px;
    font-weight: 700;
}

.contract-meta {
    color: var(--muted);
    font-size: 12px;
    margin-top: 7px;
}

.status-pill {
    display: inline-block;
    border-radius: 20px;
    background: #EAF5EF;
    color: #26754A;
    font-size: 11px;
    font-weight: 700;
    padding: 5px 11px;
}

.info-panel {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 23px;
    margin-bottom: 16px;
}

.info-panel h3 {
    font-size: 16px;
    margin-bottom: 8px;
}

.upload-panel {
    background: white;
    border: 1px dashed #C5CCD8;
    border-radius: 16px;
    padding: 27px;
    margin: 15px 0;
}

.gold-divider {
    height: 2px;
    width: 46px;
    background: var(--gold);
    margin: 13px 0 20px 0;
}

div.stButton > button {
    background: var(--navy);
    color: white;
    border: 1px solid var(--navy);
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #263D5A;
    color: white;
    border-color: #263D5A;
}

div[data-testid="stFileUploader"] {
    background: #FAFBFC;
    border-radius: 12px;
}

.stSelectbox > div > div,
.stTextInput > div > div {
    border-radius: 9px;
}

[data-testid="stExpander"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 10px;
}

div[data-testid="stAlert"] {
    border-radius: 11px;
}

.footer {
    border-top: 1px solid var(--border);
    padding-top: 18px;
    margin-top: 45px;
    color: #8A95A5;
    font-size: 12px;
    text-align: center;
}

.small-label {
    color: var(--gold);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.6px;
    text-transform: uppercase;
}

</style>
""", unsafe_allow_html=True)


def get_contracts(show_error=False):
    try:
        response = requests.get(
            f"{API_URL}/contracts/",
            timeout=30
        )
        response.raise_for_status()

        data = response.json()

        if isinstance(data, dict):
            contracts = data.get("Contracts", [])
        elif isinstance(data, list):
            contracts = data
        else:
            contracts = []

        return [
            item for item in contracts
            if isinstance(item, dict)
        ]

    except requests.RequestException as e:
        if show_error:
            st.error(f"Unable to connect to the backend: {e}")
        return []

    except (ValueError, TypeError):
        if show_error:
            st.error("The backend returned an invalid response.")
        return []


def metric_card(label, value, icon):
    st.markdown(
        f"""
        <div class="metric-card">
            <div style="display:flex;justify-content:space-between;">
                <span class="metric-label">{label}</span>
                <span class="metric-icon">{icon}</span>
            </div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def contract_card(contract):
    name = contract.get("original_name", "Untitled Contract")
    status = contract.get("status", "Uploaded")
    pages = contract.get("page_count", "N/A")
    words = contract.get("word_count", "N/A")
    date = contract.get("upload_date", "N/A")
    contract_id = contract.get("id", "N/A")

    st.markdown(
        f"""
        <div class="contract-card">
            <div style="display:flex;justify-content:space-between;gap:12px;align-items:center;">
                <div class="contract-name">📄 {name}</div>
                <span class="status-pill">{status}</span>
            </div>
            <div class="contract-meta">
                {pages} pages &nbsp; • &nbsp; {words} words
                &nbsp; • &nbsp; {date}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.expander("View contract details"):
        st.write("**Contract ID**")
        st.code(str(contract_id))
        st.write("**Filename:**", contract.get("filename", "N/A"))


with st.sidebar:
    st.markdown(
        """
        <div style="padding:14px 5px 23px 5px;">
            <div style="font-size:34px;color:#D9B56D;">⚖</div>
            <div style="font-family:'Playfair Display',serif;font-size:27px;color:white;font-weight:700;">
                Vakeel
            </div>
            <div style="font-size:10px;letter-spacing:2px;color:#D9B56D;">
                LEGAL INTELLIGENCE
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='small-label'>WORKSPACE</div>",
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Upload Contract",
            "My Contracts",
            "AI Analysis"
        ],
        label_visibility="collapsed",
        key="selected_page"
    )

    st.markdown("---")

    st.markdown(
        """
        <div style="background:#1B2B40;padding:15px;border-radius:12px;">
            <div style="color:#D9B56D;font-size:12px;font-weight:700;">
                AI POWERED
            </div>
            <div style="color:#FFFFFF;font-size:14px;font-weight:600;margin-top:5px;">
                Gemini Intelligence
            </div>
            <div style="color:#AAB6C7;font-size:11px;margin-top:5px;">
                Contract analysis and legal risk insights.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style="position:relative;margin-top:35px;color:#8291A5;font-size:11px;">
            Vakeel Contract Analysis<br>
            Version 1.0.0
        </div>
        """,
        unsafe_allow_html=True
    )


if page == "Overview":

    contracts = get_contracts(show_error=True)

    st.markdown(
        """
        <div class="hero">
            <div class="hero-label">YOUR LEGAL WORKSPACE</div>
            <h1>Clarity in every contract.</h1>
            <p>
                Analyze agreements, uncover hidden risks, and understand
                important legal clauses with AI-powered intelligence.
            </p>
            <div class="gold-divider"></div>
            <div style="color:#D9B56D;font-size:12px;font-weight:600;">
                SMARTER CONTRACTS. BETTER DECISIONS.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Workspace Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card("TOTAL CONTRACTS", len(contracts), "📁")

    with c2:
        metric_card("AI ENGINE", "Gemini", "✦")

    with c3:
        metric_card("WORKSPACE", "Active", "◉")

    st.markdown(
        '<div class="section-heading">Recent Contracts</div>',
        unsafe_allow_html=True
    )

    if contracts:
        for contract in contracts[:4]:
            contract_card(contract)
    else:
        st.markdown(
            """
            <div class="info-panel">
                <div style="font-size:28px;">📂</div>
                <h3>Your workspace is ready</h3>
                <p>No contracts have been uploaded yet.
                Start by uploading your first agreement.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div class="info-panel">
            <div class="small-label">HOW IT WORKS</div>
            <h3>From document to decision</h3>
            <div class="gold-divider"></div>
            <p>01 &nbsp; Upload your PDF or TXT contract</p>
            <p>02 &nbsp; Extract and process contract content</p>
            <p>03 &nbsp; Generate AI-powered contract insights</p>
            <p>04 &nbsp; Review the analysis and recommendations</p>
        </div>
        """,
        unsafe_allow_html=True
    )


elif page == "Upload Contract":

    st.markdown(
        '<div class="small-label">DOCUMENT MANAGEMENT</div>',
        unsafe_allow_html=True
    )

    st.title("Upload a Contract")
    st.write(
        "Add a legal agreement to your workspace for AI-powered analysis."
    )

    st.markdown(
        """
        <div class="upload-panel">
            <div style="font-size:35px;text-align:center;">📄</div>
            <h3 style="text-align:center;">Your documents, understood better.</h3>
            <p style="text-align:center;">
                Upload a PDF or TXT document to extract its contents
                and prepare it for analysis.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose a contract document",
        type=["pdf", "txt"],
        help="Supported formats: PDF and TXT"
    )

    if uploaded_file:
        st.success(f"Selected: {uploaded_file.name}")

        col1, col2 = st.columns(2)

        col1.metric("File size", f"{uploaded_file.size / 1024:.1f} KB")
        col2.metric("File type", uploaded_file.type or "Unknown")

    if st.button(
        "Upload Document  →",
        type="primary",
        use_container_width=True
    ):

        if uploaded_file is None:
            st.warning("Please select a document first.")

        else:
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type
                    )
                }

                with st.spinner("Processing your document..."):
                    response = requests.post(
                        f"{API_URL}/contracts/upload",
                        files=files,
                        timeout=120
                    )

                if response.ok:
                    result = response.json()
                    contract = result.get("contract", {})

                    st.success("Your contract has been uploaded successfully.")

                    if isinstance(contract, dict):
                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            "Pages",
                            contract.get("page_count", 0)
                        )

                        col2.metric(
                            "Words",
                            contract.get("word_count", 0)
                        )

                        col3.metric(
                            "Status",
                            contract.get("status", "Uploaded")
                        )

                        st.markdown(
                            '<div class="section-heading">Document Information</div>',
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"""
                            <div class="info-panel">
                                <h3>{contract.get("original_name", uploaded_file.name)}</h3>
                                <p>Contract ID: {contract.get("id", result.get("id", "N/A"))}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    else:
                        st.json(result)

                    st.session_state.analysis_result = None

                else:
                    st.error(f"Upload failed: {response.text}")

            except requests.RequestException as e:
                st.error(f"Connection error: {e}")

            except ValueError:
                st.error("Invalid response received from the backend.")


elif page == "My Contracts":

    st.markdown(
        '<div class="small-label">YOUR DOCUMENT LIBRARY</div>',
        unsafe_allow_html=True
    )

    st.title("My Contracts")
    st.write("Manage and review all your uploaded legal documents.")

    col1, col2 = st.columns([4, 1])

    with col2:
        if st.button("↻ Refresh", use_container_width=True):
            st.rerun()

    contracts = get_contracts(show_error=True)

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL DOCUMENTS IN YOUR LIBRARY</div>
            <div class="metric-value">{len(contracts)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">All Documents</div>',
        unsafe_allow_html=True
    )

    if contracts:
        search = st.text_input(
            "Search documents",
            placeholder="Search by contract filename..."
        )

        filtered_contracts = [
            contract for contract in contracts
            if search.lower() in contract.get(
                "original_name",
                ""
            ).lower()
        ]

        if filtered_contracts:
            for contract in filtered_contracts:
                contract_card(contract)
        else:
            st.info("No matching contracts found.")

    else:
        st.info("Your document library is currently empty.")


elif page == "AI Analysis":

    st.markdown(
        '<div class="small-label">INTELLIGENT DOCUMENT REVIEW</div>',
        unsafe_allow_html=True
    )

    st.title("AI Contract Analysis")
    st.write(
        "Select an agreement and let Gemini generate structured insights."
    )

    contracts = get_contracts(show_error=True)

    if not contracts:
        st.markdown(
            """
            <div class="info-panel">
                <div style="font-size:35px;">🔍</div>
                <h3>No contracts available</h3>
                <p>Upload a contract before starting an AI analysis.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        selected_contract = st.selectbox(
            "Choose a contract",
            contracts,
            format_func=lambda contract: contract.get(
                "original_name",
                "Untitled Contract"
            )
        )

        contract_id = selected_contract.get("id")

        st.markdown(
            f"""
            <div class="info-panel">
                <div class="small-label">SELECTED DOCUMENT</div>
                <h3>📄 {selected_contract.get("original_name", "Untitled Contract")}</h3>
                <p>
                    {selected_contract.get("page_count", "N/A")} pages
                    &nbsp; • &nbsp;
                    {selected_contract.get("word_count", "N/A")} words
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            "✦  Analyze Contract",
            type="primary",
            use_container_width=True,
            disabled=not contract_id
        ):

            try:
                with st.spinner(
                    "Gemini is reviewing your contract. Please wait..."
                ):
                    response = requests.post(
                        f"{API_URL}/analysis/analyse/{contract_id}",
                        timeout=300
                    )

                if response.ok:
                    st.session_state.analysis_result = response.json()
                    st.success("Analysis completed successfully.")

                else:
                    st.error(f"Analysis failed: {response.text}")

            except requests.RequestException as e:
                st.error(f"Connection error: {e}")

        if st.session_state.analysis_result:

            st.markdown("---")

            st.markdown(
                '<div class="small-label">AI GENERATED REPORT</div>',
                unsafe_allow_html=True
            )

            st.subheader("Analysis Results")

            result = st.session_state.analysis_result

            if isinstance(result, dict):
                st.json(result)
            else:
                st.write(result)

            st.download_button(
                label="↓ Download Analysis JSON",
                data=str(result),
                file_name="vakeel_contract_analysis.json",
                mime="application/json",
                use_container_width=True
            )


st.markdown(
    """
    <div class="footer">
        VAKEEL LEGAL INTELLIGENCE &nbsp; • &nbsp;
        POWERED BY FASTAPI AND GOOGLE GEMINI
        <br><br>
        AI-generated insights are informational and do not replace
        professional legal advice.
    </div>
    """,
    unsafe_allow_html=True
)

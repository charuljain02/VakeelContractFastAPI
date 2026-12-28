
import streamlit as st
import requests

# ---------------- CONFIGURATION ----------------

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Vakeel | Contract Analysis",
    page_icon="⚖️",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "uploaded_contract" not in st.session_state:
    st.session_state.uploaded_contract = None

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# ---------------- SIDEBAR ----------------

st.sidebar.title("⚖️ Vakeel")
st.sidebar.caption("AI-Powered Contract Analysis")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Upload Contract",
        "My Contracts",
        "AI Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Powered by FastAPI + Gemini")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("Welcome to Vakeel")
    st.write(
        "Analyse legal contracts using Artificial Intelligence."
    )

    st.divider()

    col1, col2 = st.columns(2)

    try:
        response = requests.get(
            f"{API_URL}/contracts/",
            timeout=10
        )

        if response.ok:
            data = response.json()
            contracts = data.get("contracts", data)
            total = len(contracts) if isinstance(contracts, list) else 0
        else:
            total = 0

    except requests.RequestException:
        total = 0
        st.warning("Backend is not reachable.")

    col1.metric("Uploaded Contracts", total)
    col2.metric(
        "AI Engine",
        "Gemini"
    )

    st.info(
        "Upload your contract, analyse its clauses, "
        "and identify potential legal risks."
    )


# ---------------- UPLOAD CONTRACT ----------------

elif page == "Upload Contract":

    st.title("Upload Contract")
    st.write("Upload a PDF or TXT legal contract.")

    uploaded_file = st.file_uploader(
        "Choose your contract",
        type=["pdf", "txt"]
    )

    if st.button("Upload Contract", type="primary"):

        if uploaded_file is None:
            st.warning("Please select a file first.")

        else:
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type
                    )
                }

                with st.spinner("Uploading contract..."):

                    response = requests.post(
                        f"{API_URL}/contracts/upload",
                        files=files,
                        timeout=120
                    )

                if response.ok:

                    result = response.json()

                    st.session_state.uploaded_contract = result

                    st.success("Contract uploaded successfully!")

                    st.json(result)

                else:
                    st.error(
                        f"Upload failed: {response.text}"
                    )

            except requests.RequestException as e:
                st.error(f"Connection error: {e}")


# ---------------- MY CONTRACTS ----------------

elif page == "My Contracts":

    st.title("My Contracts")

    if st.button("Refresh Contracts"):

        try:
            response = requests.get(
                f"{API_URL}/contracts/",
                timeout=30
            )

            if response.ok:

                data = response.json()
                contracts = data.get("contracts", data)

                if contracts:
                    st.success("Contracts retrieved successfully!")

                    for contract in contracts:
                        with st.expander(
                            contract.get(
                                "original_name",
                                "Untitled Contract"
                            )
                        ):
                            st.write(
                                "**Contract ID:**",
                                contract.get("id")
                            )

                            st.write(
                                "**Upload Date:**",
                                contract.get("upload_date")
                            )

                            st.write(
                                "**Status:**",
                                contract.get("status")
                            )

                else:
                    st.info("No contracts uploaded yet.")

            else:
                st.error(response.text)

        except requests.RequestException as e:
            st.error(f"Connection error: {e}")


# ---------------- AI ANALYSIS ----------------

elif page == "AI Analysis":

    st.title("AI Contract Analysis")

    st.write(
        "Enter the ID of an uploaded contract to analyse it."
    )

    contract_id = st.text_input("Contract ID")

    if st.button("Analyse Contract", type="primary"):

        if not contract_id.strip():
            st.warning("Please enter a contract ID.")

        else:

            try:
                with st.spinner(
                    "Gemini is analysing your contract..."
                ):

                    response = requests.post(
                        f"{API_URL}/analysis/analyse/{contract_id.strip()}",
                        timeout=300
                    )

                if response.ok:

                    result = response.json()

                    st.session_state.analysis_result = result

                    st.success("Analysis completed successfully!")

                else:
                    st.error(response.text)

            except requests.RequestException as e:
                st.error(f"Connection error: {e}")

    # Display analysis
    if st.session_state.analysis_result:

        st.divider()
        st.subheader("Analysis Results")

        st.json(st.session_state.analysis_result)

import streamlit as st
import pandas as pd
import sqlite3
import json
from datetime import date, time, datetime
import uuid
import os
from io import BytesIO

st.set_page_config(page_title="EDC Form", layout="wide")

#st.title("Electronic Data Capture (EDC) Form")
st.markdown("""
<div style="
    background:#000075;
    padding:24px 28px;
    border-radius:8px;
    margin-bottom:24px;
">

<h1 style="
    color:#FFFFFF;
    margin:0;
    font-family:'Wallace Sans', Arial, sans-serif;
    font-weight:300;
    font-size:32pt;
    line-height:1.1;
">
Electronic Data Capture (EDC)
</h1>

<p style="
    color:#d6dbfc;
    margin-top:10px;
    margin-bottom:0;
    font-family:'Wallace Sans', Arial, sans-serif;
    font-weight:300;
    font-size:19pt;
    line-height:1.2;
">
Abbott Diagnostics Research
</p>

<div style="
    margin-top:14px;
    width:80px;
    height:3px;
    background:#97a3f5;
    border-radius:2px;
"></div>

</div>
""", unsafe_allow_html=True)


with st.sidebar:
    st.image("ABBOTT_FIXED_SIGNATURE_LOGO_RGB.png", width=360)
    #st.markdown("---")
# ==========================================
# Sidebar
# ==========================================
with st.sidebar:

    st.header("Administration")

    with st.expander("⚠️ Factory Reset Database"):

        confirm_delete = st.checkbox(
            "I understand this action cannot be undone.",
            key="reset_confirm")

        if st.button(
            "Factory Reset",
            type="primary"
        ):

            if not confirm_delete:
                st.error(
                    "Please confirm deletion first."
                )
            else:
                # Remove SQLite database file
                if os.path.exists("edc.db"):
                    os.remove("edc.db")

                # Create empty CSV template

                columns = [
                    # Demographics
                    "UniqueIdentifier",
                    "SID",
                    "DateOfBirth",
                    "Age",
                    "AgeUnit",
                    "Sex",
                    "Race",
                    "Ethnicity",

                    # Inclusion Criteria
                    "Age18AndOlder",
                    "AsymptomaticHF",

                    # Risk Factors
                    "Hypertension",
                    "Prediabetes",
                    "Type1DM",
                    "Type2DM",
                    "Obesity",
                    "CKD",
                    "ASCVD",
                    "StableCAD",
                    "PriorMI",
                    "KnownCAD",
                    "AtrialFibrillation",
                    "OtherArrhythmia",
                    "ValvularHeartDisease",
                    "CardiotoxicTherapy",
                    "FamilyHistoryCardiomyopathy",
                    "CardiomyopathyPredisposition",

                    # Exclusion Criteria
                    "EDPatient",
                    "AcuteCarePatient",
                    "PriorCurrentSymptomaticHF",
                    "AcuteDyspnea",
                    "ACSWithin30Days",
                    "SepsisAcuteIllness",
                    "DialysisDependentKidneyFailure",

                    # Sample Information
                    "TubeType",
                    "CollectionDate",
                    "CollectionTime",
                    "DrawDate",
                    "CentrifugationDate",
                    "CentrifugationTime",
                    "GMinutes",
                    "FreezeDate",
                    "FreezeTime",

                    # Audit
                    "RecordSaveDateTime"
                ]

                empty_df = pd.DataFrame(
                    columns=columns
                )

                csv_data = empty_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.success(
                    "EDC database has been reset successfully."
                )

# --------------------------------------------------
# Form
# --------------------------------------------------
with st.form("edc_form",
                 clear_on_submit=True):
        
    # --------------------------------------------------
    # Demographic Information
    # --------------------------------------------------
    st.header("Demographic Information")

    col1, col2 = st.columns(2)

    with col1:
        if "unique_id" not in st.session_state:
            st.session_state.unique_id = str(uuid.uuid4())[:8].upper()

        unique_id = st.text_input(
            "1. Unique Identifier",
            value=st.session_state.unique_id,
            disabled=True
            )

        sid = st.text_input(
        "2. SID"
        )

        dob = st.date_input("3. Date of Birth",
                            value="today",
                            format="MM/DD/YYYY",
                            min_value=date(1900, 1, 1),
                            max_value="today")
    
        age = st.number_input(
            "4. Age",
            min_value=18,
            step=1,
            format="%d"
            )

        ageunit = st.selectbox(
            "Age Unit",
            ["Years",
            "Months",
            "Days"
            ]
            )

    with col2:
        sex = st.selectbox(
            "5. Sex",
            ["", "Male", "Female", "Intersex", "Unknown"]
        )

        race = st.multiselect(
            "6. Race (Select all that apply)",
            [
                "American Indian or Alaska Native",
                "Asian",
                "Black or African American",
                "Native Hawaiian or Other Pacific Islander",
                "White",
                "Not Reported",
                "Unknown"
            ],
            max_selections=3
        )

        ethnicity = st.selectbox(
        "7. Ethnicity",
        [
        "",
        "Hispanic or Latino",
        "Not Hispanic or Latino",
        "Not Reported",
        "Unknown"
        ]
        )
    st.divider()  # horizontal rule

    # --------------------------------------------------
    # Demographic Information
    # --------------------------------------------------
    st.header("Clinical Information")

# =====================================================
# SUBJECT ELIGIBILITY
# =====================================================

    st.subheader("Subject Eligibility")

    with st.expander("Inclusion Criteria", expanded=True):
        st.markdown("### Inclusion Criteria")

        age_check = st.radio(
            "Age 18 and older",
            ["Yes", "No"],
            horizontal=True
        )
        asymptomatic = st.radio(
            "No current or prior HF signs/symptoms",
            ["Yes", "No"],
            horizontal=True
        )

        st.markdown("###### Heart Failure Risk Factors")

        col1, col2 = st.columns(2)

        with col1:
            hypertension = st.checkbox("Hypertension")
            prediabetes = st.checkbox("Pre-diabetes")
            type1_dm = st.checkbox("Type 1 Diabetes Mellitus")
            type2_dm = st.checkbox("Type 2 Diabetes Mellitus")
            obesity = st.checkbox("Obesity")
            ckd = st.checkbox("Chronic Kidney Disease")

        with col2:
            ascvd = st.checkbox("Established ASCVD")
            stable_cad = st.checkbox("Stable Coronary Artery Disease")
            prior_mi = st.checkbox("Prior Myocardial Infarction")
            cad = st.checkbox("Known Coronary Artery Disease")
            afib = st.checkbox("Atrial Fibrillation")
            arrhythmia = st.checkbox("Other Clinically Relevant Arrhythmia")
            valve = st.checkbox("Valvular Heart Disease")
            cardiotoxic = st.checkbox("Exposure to Cardiotoxic Therapy")
            fam_cardiomyopathy = st.checkbox("Family History of Cardiomyopathy")
            predisposition = st.checkbox("Known Predisposition to Cardiomyopathy")

        # risk_factor_count = sum([
        #     hypertension,
        #     prediabetes,
        #     type1_dm,
        #     type2_dm,
        #     obesity,
        #     ckd,
        #     ascvd,
        #     stable_cad,
        #     prior_mi,
        #     cad,
        #     afib,
        #     arrhythmia,
        #     valve,
        #     cardiotoxic,
        #     fam_cardiomyopathy,
        #     predisposition
        # ])

        # st.info(f"Risk Factors Selected: {risk_factor_count}")

    # =====================================================
    # EXCLUSION CRITERIA
    # =====================================================

    with st.expander("Exclusion Criteria", expanded=True):
        st.markdown("### Exclusion Criteria")

        ed_patient = st.checkbox("Patient in Emergency Department")
        acute_care = st.checkbox("Patient in Acute Care Setting")
        prior_current_hf = st.checkbox("Prior or current Symptomatic Heart Failure")

        dyspnea = st.checkbox("Acute Dyspnea")
        acs = st.checkbox("Acute Coronary Syndrome within 30 days")
        sepsis = st.checkbox("Sepsis / Acute Illness")
        dialysis = st.checkbox("Dialysis-dependent Kidney Failure")

        # exclusion_present = any([
        #     ed_patient,
        #     acute_care,
        #     prior_current_hf,
        #     dyspnea,
        #     acs,
        #     sepsis,
        #     dialysis
        # ])

    # # =====================================================
    # # SPECIMEN INFORMATION
    # # =====================================================

    # st.subheader("3. Specimen Information")

    # col1, col2 = st.columns(2)

    # with col1:

    #     collection_date = st.date_input(
    #         "Collection Date"
    #     )



    # with col2:
    #     collection_time = st.time_input(
    #         "Collection Time"
    #     )

    #     testing_date = st.date_input(
    #         "Testing Completion Date"
    #     )

    #     testing_time = st.time_input(
    #         "Testing Completion Time"
    #     )

    # collection_dt = datetime.combine(
    #     collection_date,
    #     collection_time
    # )

    # testing_dt = datetime.combine(
    #     testing_date,
    #     testing_time
    # )

    # hours_elapsed = (
    #     testing_dt - collection_dt
    # ).total_seconds() / 3600

    # within_8_hours = (
    #     hours_elapsed >= 0 and
    #     hours_elapsed <= 8
    # )

    # if hours_elapsed >= 0:
    #     st.write(
    #         f"Elapsed Time: {hours_elapsed:.2f} hours"
    #     )

    # if within_8_hours:
    #     st.success("Testing completed within 8 hours")
    # else:
    #     st.error("Testing NOT completed within 8 hours")

    # # =====================================================
    # # SPECIMEN HANDLING
    # # =====================================================

    # st.subheader("4. Specimen Handling")

    # tested_fresh = st.radio(
    #     "Tested Fresh",
    #     ["Yes", "No"],
    #     horizontal=True
    # )

    # stored_per_ifu = st.radio(
    #     "Stored per IFU",
    #     ["Yes", "No"],
    #     horizontal=True
    # )

    # aliquot_created = st.radio(
    #     "Aliquot Created",
    #     ["Yes", "No"],
    #     horizontal=True
    # )

    # if aliquot_created == "Yes":

    #     frozen_future = st.radio(
    #         "Frozen for Future Testing",
    #         ["Yes", "No"],
    #         horizontal=True
    #     )

    #     storage_temp = st.number_input(
    #         "Storage Temperature (°C)",
    #         value=-70.0
    #     )

    #     if storage_temp <= -70:
    #         st.success("Storage temperature acceptable")
    #     else:
    #         st.warning(
    #             "Temperature should be -70°C or colder"
    #         )

    # =====================================================
    # SPECIMEN ACCOUNTABILITY
    # =====================================================

    # st.subheader("5. Specimen Accountability")

    # specimen_status = st.selectbox(
    #     "Specimen Status",
    #     [
    #         "Active",
    #         "Consumed",
    #         "Destroyed",
    #         "Returned",
    #         "Removed from Study"
    #     ]
    # )

    # removal_reason = ""

    # if specimen_status == "Removed from Study":

    #     removal_reason = st.selectbox(
    #         "Reason for Removal",
    #         [
    #             "Inadequate specimen volume",
    #             "Improper specimen handling",
    #             "Storage deviation",
    #             "Labeling error",
    #             "Specimen integrity issue",
    #             "Testing not completed within 8 hours",
    #             "Other"
    #         ]
    #     )

    #     if removal_reason == "Other":
    #         removal_other = st.text_area(
    #             "Specify Other Reason"
    #         )

    #     replacement_required = st.radio(
    #         "Replacement Required",
    #         ["Yes", "No"],
    #         horizontal=True
    #     )

    # =====================================================
    # ENROLLMENT ELIGIBILITY
    # =====================================================

    # st.subheader("6. Eligibility Summary")

    # eligible = (
    #     age >= 18 and
    #     asymptomatic == "Yes" and
    #     risk_factor_count >= 1 and
    #     not exclusion_present
    # )

    # if eligible:
    #     st.success("✅ ELIGIBLE FOR ENROLLMENT")
    # else:
    #     st.error("❌ NOT ELIGIBLE FOR ENROLLMENT")

    # summary = {
    #     "Age >=18": age >= 18,
    #     "Asymptomatic": asymptomatic == "Yes",
    #     "Risk Factor Present": risk_factor_count >= 1,
    #     "No Exclusions": not exclusion_present
    # }

    # st.json(summary)
    st.divider()  # horizontal rule
    # --------------------------------------------------
    # Sample Information
    # --------------------------------------------------
    st.header("Sample Information")
    collection_date = st.date_input(
            "9. Collection Date",
            format="MM/DD/YYYY",
            key="collection_date"
        )

    collection_time = st.time_input(
            "10. collection Time",
            value=time(0, 0, 0),
            step=1
        )
    tube_type = st.selectbox(
        "8. Tube Type",
        [
            # "",
            "Lithium Heparin",
            "Lithium Heparin Separator",
            # "Serum Separator Tube (SST, Gold/Tiger Top)",
            # "Serum Tube (Red Top)",
            # "K2 EDTA (Lavender Top)",
            # "K3 EDTA (Lavender Top)",
            # "Lithium Heparin PST (Light Green Top)",
            # "Lithium Heparin (Green Top)",
            # "Sodium Heparin (Green Top)",
            # "Sodium Citrate 3.2% (Light Blue Top)",
            # "Fluoride/Oxalate (Gray Top)",
            # "PAXgene RNA Tube",
            # "PAXgene DNA Tube",
            # "BD Barricor Plasma Tube",
            # "CPT Cell Preparation Tube",
            # "Microtainer EDTA",
            # "Microtainer Serum",
            # "Other",
        ],
        placeholder="Lithium Heparin (Green Top)",
        accept_new_options=False,
        disabled=False
    )

    draw_date = st.date_input(
        "9. Draw Date",
        format="MM/DD/YYYY",
        key="draw_date"
    )

    draw_time = st.time_input(
        "10. Draw Time",
        value=time(0, 0, 0),
        step=1
    )

    centrifugation_date = st.date_input(
        "11. Centrifugation Date",
        format="MM/DD/YYYY",
    )

    centrifugation_time = st.time_input(
        "12. Centrifugation Time",
        key="centrifugation_time",
        value=time(0, 0, 0),
        step=1
    )

    g_minutes =  st.number_input(
        "13. G-Minutes",
        value=None
        )

    # centrifugation_speed = st.number_input(
    #     "13. Centrifugation Speed (RPM/RCF)",
    #     min_value=0,
    #     step=1,
    #     format="%d"
    # )

    # centrifugation_duration = st.number_input(
    #     "14. Centrifugation Duration (minutes)",
    #     min_value=0,
    #     format="%d"
    # )

    freeze_date = st.date_input(
        "14. Freeze Date",
            format="MM/DD/YYYY", 
            value=None, 
            disabled=True
    )

    freeze_time = st.time_input(
        "15. Freeze Time",
        key="freeze_time",
        #value=time(0, 0, 0),
        value=None,
        disabled=True,
        step=1
    )

    st.divider()  # horizontal rule

    # --------------------------------------------------
    # Save
    # --------------------------------------------------
    # Form submit button
    submitted = st.form_submit_button("Save Record")


# --------------------------------------------------
# Save
# --------------------------------------------------
if submitted:

    data = {
        # Demographics
        "UniqueIdentifier": unique_id,
        "SID": sid,
        "DateOfBirth": str(dob),
        "Age": age,
        "AgeUnit": ageunit,
        "Sex": sex,
        "Race": json.dumps(race),
        "Ethnicity": ethnicity,

        # Inclusion Criteria
        "Age18AndOlder": age_check,
        "AsymptomaticHF": asymptomatic,

        # Risk Factors
        "Hypertension": hypertension,
        "Prediabetes": prediabetes,
        "Type1DM": type1_dm,
        "Type2DM": type2_dm,
        "Obesity": obesity,
        "CKD": ckd,
        "ASCVD": ascvd,
        "StableCAD": stable_cad,
        "PriorMI": prior_mi,
        "KnownCAD": cad,
        "AtrialFibrillation": afib,
        "OtherArrhythmia": arrhythmia,
        "ValvularHeartDisease": valve,
        "CardiotoxicTherapy": cardiotoxic,
        "FamilyHistoryCardiomyopathy": fam_cardiomyopathy,
        "CardiomyopathyPredisposition": predisposition,

        # Exclusion Criteria
        "EDPatient": ed_patient,
        "AcuteCarePatient": acute_care,
        "PriorCurrentSymptomaticHF": prior_current_hf,
        "AcuteDyspnea": dyspnea,
        "ACSWithin30Days": acs,
        "SepsisAcuteIllness": sepsis,
        "DialysisDependentKidneyFailure": dialysis,

        # Sample Information
        "TubeType": tube_type,
        "CollectionDate": str(collection_date),
        "CollectionTime": str(collection_time),
        "DrawDate": str(draw_date),
        "DrawTime": str(draw_time),
        "CentrifugationDate": str(centrifugation_date),
        "CentrifugationTime": str(centrifugation_time),
        "GMinutes": g_minutes,

        # Frozen Storage
        "FreezeDate": str(freeze_date) if freeze_date else "",
        "FreezeTime": str(freeze_time) if freeze_time else "",

        # Audit Trail
        "RecordSaveDateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    df = pd.DataFrame([data])

    conn = sqlite3.connect("edc.db")
    df.to_sql(
        "edc_records",
        conn,
        if_exists="append",
        index=False,
    )
    conn.close()

    st.success("Record saved successfully.")

    # Generate a new subject ID
    st.session_state.unique_id = str(uuid.uuid4())[:8].upper()

    # Refresh page
    st.rerun()

# --------------------------------------------------
# Export
# --------------------------------------------------
if st.button("Prepare CSV File to download"):

    conn = sqlite3.connect("edc.db")

    try:
        export_df = pd.read_sql(
            "SELECT * FROM edc_records",
            conn,
        )
    except pd.errors.DatabaseError:
        export_df = pd.DataFrame()
    finally:
        conn.close()

    csv_data = export_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download CSV File",
        data=csv_data,
        file_name="EDC_Export.csv",
        mime="text/csv"
    )

st.divider()

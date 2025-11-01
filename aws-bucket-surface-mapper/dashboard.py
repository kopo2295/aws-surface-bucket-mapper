import streamlit as st
import json

#load findings
with open("reports/findings.json") as f:
    data = json.load(f)

st.title("AWS S3 Surface Mapper Dashboard")

total_buckets = len(data)
st.write(f"Total risky buckets: {total_buckets}")

if total_buckets == 0:
    st.success("No risky buckets detected!")
else:
    #create expandable sections for each bucket
    for bucket in data:
        with st.expander(f"Bucket: {bucket['bucket']}"):
            st.markdown("Issues found: ")
            st.warning(", ".join(bucket.get("issues", ["No issues listed"])))
            exposed_objects = bucket.get("exposed_objects")
            if exposed_objects:
                st.markdown("Exposed Objects: ")
                st.code("\n".join(exposed_objects))
            else:
                st.info("No exposed objects detected.")




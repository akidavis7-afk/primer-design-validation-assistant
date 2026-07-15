import pandas as pd, streamlit as st, yaml
from src.core import read_fasta_text, analyze_pair
cfg=yaml.safe_load(open('configs/default.yaml'))
st.set_page_config(page_title=cfg['app_title'],layout='wide'); st.title(cfg['app_title'])
target=st.text_area('Target sequence or FASTA',height=160)
primers=st.file_uploader('Primer CSV with pair_id, forward, reverse',type=['csv'])
if target and primers and st.button('Validate primers'):
    seq=read_fasta_text(target); df=pd.read_csv(primers)
    rows=[{'pair_id':r['pair_id'],**analyze_pair(seq,r['forward'],r['reverse'])} for _,r in df.iterrows()]
    out=pd.DataFrame(rows); st.dataframe(out,use_container_width=True)
    st.download_button('Download report',out.to_csv(index=False),'primer_report.csv')

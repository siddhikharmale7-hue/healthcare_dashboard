import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(layout='wide',page_title='Healthcare Dashboard')
st.title('🏥 Healthcare Analytics Dashboard')
f=st.file_uploader('Upload CSV',type='csv')
if f: df=pd.read_csv(f)
else:
    df=pd.DataFrame({
    'Patient_ID':[1,2,3,4],
    'Age':[25,40,60,35],
    'Gender':['Male','Female','Male','Female'],
    'Disease':['Diabetes','Asthma','Hypertension','Diabetes'],
    'BMI':[22.1,27.4,31.2,24.8],
    'Systolic_BP':[120,135,150,118],
    'Diastolic_BP':[80,88,95,76]})
c1,c2,c3=st.columns(3)
c1.metric('Patients',len(df))
c2.metric('Avg BMI',round(df.BMI.mean(),1))
c3.metric('Avg Age',round(df.Age.mean(),1))
st.plotly_chart(px.histogram(df,x='Age',title='Age Distribution'),use_container_width=True)
st.plotly_chart(px.bar(df['Disease'].value_counts().reset_index(),x='Disease',y='count',title='Disease Distribution'),use_container_width=True)
st.plotly_chart(px.pie(df,names='Gender',title='Gender'),use_container_width=True)
st.plotly_chart(px.box(df,y='BMI',color='Gender',title='BMI Analysis'),use_container_width=True)
st.plotly_chart(px.scatter(df,x='Systolic_BP',y='Diastolic_BP',color='Disease',size='BMI',title='Blood Pressure Analysis'),use_container_width=True)
st.dataframe(df,use_container_width=True)

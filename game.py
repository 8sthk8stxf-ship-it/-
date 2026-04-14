import random
import streamlit as st

if 'num' not in st.session_state:
    st.session_state.num = random.randint(1, 100)

if 'message' not in st.session_state:
    st.session_state.message = ''

if 'guess' not in st.session_state:
    st.session_state.guess = 1

st.title('猜数字游戏')
st.write('我已经想好了一个1到100之间的数字，你能猜到它吗？')

st.number_input('请输入你的猜测：', min_value=1, max_value=100, step=1, key='guess')

if st.button('提交'):
    if st.session_state.guess < st.session_state.num:
        st.session_state.message = '太小了！再试一次。'
    elif st.session_state.guess > st.session_state.num:
        st.session_state.message = '太大了！再试一次。'
    else:
        st.session_state.message = f'恭喜你，猜对了！就是{st.session_state.num}！'
        st.session_state.num = random.randint(1, 100)
        st.balloons()

if st.button('重新开始'):
    st.session_state.num = random.randint(1, 100)
    st.session_state.guess = 1
    st.session_state.message = '游戏已重置，开始新一轮吧！'

if st.session_state.message:
    st.write(st.session_state.message)

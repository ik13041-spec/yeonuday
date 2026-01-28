import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="네이버 블로그 자동 글쓰기", layout="centered")
st.title("✍️ 네이버 블로그 자동 글쓰기")
st.markdown("제목과 키워드만 입력하면 블로그 글이 자동 생성됩니다.")

client = OpenAI()

title = st.text_input("① 글 제목 (필수)")
keywords = st.text_input("② 키워드 (쉼표로 구분)", placeholder="예: 아기 침, 침 많이 흘리는 아기")
purpose = st.text_input("③ 글 목적 (선택)")
experience = st.text_area("④ 내 경험 한 줄 (선택)")

if st.button("🪄 블로그 글 생성하기"):
    if not title or not keywords:
        st.warning("제목과 키워드는 꼭 입력해주세요.")
    else:
        prompt = f"""
너는 네이버 블로그 전문 작가다.

[제목]
{title}

[키워드]
{keywords}

[글 목적]
{purpose}

[개인 경험]
{experience}

조건:
- HTML 형식
- <h1>, <h2>, <p> 사용
- 친근한 블로그 말투
- SEO 고려
- 1200~1500자
- AI 느낌 없이 사람처럼

구성:
1. 공감 도입
2. 핵심 설명
3. 도움되는 정보
4. 실제 팁
5. 정리 멘트
"""

        with st.spinner("글 생성 중..."):
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}],
            )

        result = response.choices[0].message.content
        st.text_area("📄 생성된 블로그 글 (복사해서 사용)", result, height=400)

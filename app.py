"""
개발자 적성 테스트 웹 애플리케이션
Student ID: 2025404032
Name: 정시은

Streamlit 캐싱을 사용하여 퀴즈 데이터를 효율적으로 로드합니다.
"""

import streamlit as st
import json

# 페이지 설정
st.set_page_config(
    page_title="개발자 적성 테스트",
    page_icon="💻",
    layout="centered"
)

# 커스텀 CSS 스타일 (하늘색 테마)
st.markdown("""
<style>
    .stApp {
        background-color: #f0f8ff;
    }
    .main-header {
        background: linear-gradient(135deg, #87CEEB, #4A90D9);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .quiz-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .result-card {
        background: linear-gradient(135deg, #87CEEB, #5BA3D9);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
    }
    .info-box {
        background: #e8f4f8;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #4A90D9;
    }
</style>
""", unsafe_allow_html=True)

# 사용자 데이터 (간단한 딕셔너리)
users = {
    "admin": "1234",
    "student": "password",
    "test": "test"
}

# 개발자 유형 정보 (한국어)
developer_types = {
    "frontend": {
        "name": "프론트엔드 개발자",
        "description": "사용자가 직접 보고 상호작용하는 웹 인터페이스를 개발합니다. 아름다운 디자인과 부드러운 사용자 경험을 만드는 것을 좋아합니다.",
        "skills": ["HTML/CSS", "JavaScript", "React/Vue", "TypeScript", "반응형 디자인"]
    },
    "backend": {
        "name": "백엔드 개발자",
        "description": "서버, 데이터베이스, API 등 시스템의 핵심 로직을 개발합니다. 안정적이고 효율적인 시스템 구축을 추구합니다.",
        "skills": ["Python/Java/Node.js", "데이터베이스", "REST API", "클라우드 서비스", "시스템 설계"]
    },
    "data": {
        "name": "데이터 분석가",
        "description": "데이터를 수집, 분석하여 비즈니스 인사이트를 도출합니다. 숫자와 패턴에서 의미를 찾아내는 것을 즐깁니다.",
        "skills": ["Python/R", "SQL", "데이터 시각화", "통계 분석", "Excel/Tableau"]
    },
    "ai": {
        "name": "AI 엔지니어",
        "description": "머신러닝과 딥러닝 모델을 개발하고 서비스에 적용합니다. 인공지능으로 세상을 바꾸는 것에 열정이 있습니다.",
        "skills": ["Python", "TensorFlow/PyTorch", "머신러닝", "딥러닝", "수학/통계"]
    },
    "devops": {
        "name": "DevOps 엔지니어",
        "description": "개발과 운영을 연결하여 자동화된 배포 파이프라인을 구축합니다. 시스템의 안정성과 효율성을 책임집니다.",
        "skills": ["Docker/Kubernetes", "CI/CD", "클라우드(AWS/GCP)", "Linux", "모니터링"]
    },
    "qa": {
        "name": "QA 엔지니어",
        "description": "소프트웨어의 품질을 보장하기 위해 테스트를 설계하고 실행합니다. 버그를 찾아내고 품질을 개선하는 것에 보람을 느낍니다.",
        "skills": ["테스트 자동화", "Selenium/Cypress", "테스트 케이스 설계", "버그 리포팅", "성능 테스트"]
    },
    "pm": {
        "name": "프로덕트 매니저",
        "description": "제품의 전략과 로드맵을 수립하고 팀을 이끌어 성공적인 제품을 만듭니다. 사용자와 비즈니스 가치를 연결합니다.",
        "skills": ["제품 기획", "데이터 분석", "커뮤니케이션", "애자일/스크럼", "사용자 리서치"]
    },
    "uiux": {
        "name": "UI/UX 디자이너",
        "description": "사용자 중심의 직관적이고 아름다운 인터페이스를 설계합니다. 기술과 예술의 조화를 추구합니다.",
        "skills": ["Figma/Sketch", "사용자 리서치", "프로토타이핑", "디자인 시스템", "인터랙션 디자인"]
    },
    "security": {
        "name": "보안 엔지니어",
        "description": "시스템과 데이터를 보호하기 위한 보안 솔루션을 개발하고 관리합니다. 해킹과 취약점으로부터 조직을 지킵니다.",
        "skills": ["네트워크 보안", "암호학", "침투 테스트", "보안 감사", "SIEM"]
    },
    "game": {
        "name": "게임 개발자",
        "description": "재미있고 몰입감 있는 게임을 개발합니다. 창의력과 기술력을 결합하여 플레이어에게 즐거움을 선사합니다.",
        "skills": ["Unity/Unreal", "C#/C++", "게임 물리", "3D 그래픽", "게임 디자인"]
    }
}


@st.cache_data
def load_quiz_data():
    """
    퀴즈 데이터를 JSON 파일에서 로드합니다.
    
    @st.cache_data를 사용하는 이유:
    - 퀴즈 데이터를 매번 파일에서 읽지 않고 캐시하여 성능을 향상시킵니다.
    - 여러 사용자가 접속해도 데이터를 한 번만 로드합니다.
    - 앱이 새로고침되어도 캐시된 데이터를 재사용합니다.
    """
    with open("quiz_data.json", "r", encoding="utf-8") as f:
        return json.load(f)


def init_session_state():
    """세션 상태 초기화"""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "username" not in st.session_state:
        st.session_state.username = ""
    if "quiz_started" not in st.session_state:
        st.session_state.quiz_started = False
    if "quiz_completed" not in st.session_state:
        st.session_state.quiz_completed = False
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "scores" not in st.session_state:
        st.session_state.scores = {
            "frontend": 0, "backend": 0, "data": 0, "ai": 0, "devops": 0,
            "qa": 0, "pm": 0, "uiux": 0, "security": 0, "game": 0
        }


def show_student_info():
    """학생 정보 표시"""
    st.markdown("""
    <div class="main-header">
        <h1>💻 개발자 적성 테스트</h1>
        <p>나에게 맞는 개발자 유형을 찾아보세요!</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p><strong>학번:</strong> 2025404032</p>
        <p><strong>이름:</strong> 정시은</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")


def login_screen():
    """로그인 화면"""
    show_student_info()
    
    st.subheader("🔐 로그인")
    
    with st.container():
        username = st.text_input("아이디", placeholder="아이디를 입력하세요")
        password = st.text_input("비밀번호", type="password", placeholder="비밀번호를 입력하세요")
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("로그인", use_container_width=True):
                if username in users and users[username] == password:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error("아이디 또는 비밀번호가 올바르지 않습니다.")
        
        st.info("💡 테스트 계정: admin / 1234")


def quiz_screen():
    """퀴즈 화면"""
    st.markdown("""
    <div class="main-header">
        <h1>📝 개발자 적성 퀴즈</h1>
        <p>10개의 질문에 답변해주세요</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 캐시된 퀴즈 데이터 로드
    quiz_data = load_quiz_data()
    questions = quiz_data["questions"]
    
    # 진행률 표시
    answered = len(st.session_state.answers)
    st.progress(answered / len(questions))
    st.write(f"진행률: {answered}/{len(questions)} 문항 완료")
    
    # 퀴즈 질문 표시
    for i, q in enumerate(questions):
        with st.container():
            st.markdown(f"### Q{i+1}. {q['question']}")
            
            choices = [choice["text"] for choice in q["choices"]]
            answer = st.radio(
                f"선택하세요 (Q{i+1})",
                choices,
                key=f"q_{i}",
                index=None,
                label_visibility="collapsed"
            )
            
            if answer:
                st.session_state.answers[i] = answer
                # 점수 업데이트
                for choice in q["choices"]:
                    if choice["text"] == answer:
                        for dev_type, score in choice["scores"].items():
                            st.session_state.scores[dev_type] += score
            
            st.divider()
    
    # 결과 보기 버튼
    if len(st.session_state.answers) == len(questions):
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🎯 결과 보기", use_container_width=True):
                st.session_state.quiz_completed = True
                st.rerun()


def result_screen():
    """결과 화면"""
    st.markdown("""
    <div class="main-header">
        <h1>🎉 테스트 결과</h1>
        <p>당신에게 어울리는 개발자 유형은?</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 최고 점수 유형 찾기
    scores = st.session_state.scores
    max_type = max(scores, key=scores.get)
    result = developer_types[max_type]
    
    # 결과 표시
    st.markdown(f"""
    <div class="result-card">
        <h2>🏆 {result['name']}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    
    # 설명
    st.subheader("📌 직무 설명")
    st.info(result["description"])
    
    # 추천 스킬
    st.subheader("🛠️ 추천 스킬")
    cols = st.columns(len(result["skills"]))
    for i, skill in enumerate(result["skills"]):
        with cols[i]:
            st.markdown(f"**{skill}**")
    
    # 점수 분포
    st.subheader("📊 유형별 점수")
    chart_data = {developer_types[k]["name"]: v for k, v in scores.items()}
    st.bar_chart(chart_data)
    
    # 다시 시작 버튼
    st.write("")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 다시 테스트하기", use_container_width=True):
            st.session_state.quiz_completed = False
            st.session_state.answers = {}
            st.session_state.scores = {
                "frontend": 0, "backend": 0, "data": 0, "ai": 0, "devops": 0,
                "qa": 0, "pm": 0, "uiux": 0, "security": 0, "game": 0
            }
            st.rerun()


def main():
    """메인 함수"""
    init_session_state()
    
    # 사이드바 (로그인 상태일 때만 표시)
    if st.session_state.logged_in:
        with st.sidebar:
            st.write(f"👤 {st.session_state.username}님 환영합니다!")
            if st.button("로그아웃"):
                st.session_state.logged_in = False
                st.session_state.quiz_completed = False
                st.session_state.answers = {}
                st.session_state.scores = {
                    "frontend": 0, "backend": 0, "data": 0, "ai": 0, "devops": 0,
                    "qa": 0, "pm": 0, "uiux": 0, "security": 0, "game": 0
                }
                st.rerun()
    
    # 화면 전환 로직
    if not st.session_state.logged_in:
        login_screen()
    elif st.session_state.quiz_completed:
        result_screen()
    else:
        quiz_screen()


if __name__ == "__main__":
    main()

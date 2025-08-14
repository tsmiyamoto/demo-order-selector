import random
import time

import streamlit as st


def main():
    st.set_page_config(page_title="🎯 発表順ルーレット", page_icon="🎲", layout="wide")

    st.title("🎯 発表順決めルーレット")

    # セッション状態の初期化
    if "participants" not in st.session_state:
        st.session_state.participants = []
    if "selected_order" not in st.session_state:
        st.session_state.selected_order = []
    if "remaining_participants" not in st.session_state:
        st.session_state.remaining_participants = []

        # サイドバーで参加者管理
    with st.sidebar:
        st.header("👥 参加者管理")

        # フォーム使用でEnter確定を可能に
        with st.form("add_participant_form", clear_on_submit=True):
            new_name = st.text_input("名前を入力", placeholder="例: 田中さん")
            submitted = st.form_submit_button("追加", type="primary", use_container_width=True)

            if submitted and new_name:
                if new_name not in st.session_state.participants:
                    st.session_state.participants.append(new_name)
                    st.session_state.remaining_participants = st.session_state.participants.copy()
                    st.success(f"「{new_name}」を追加しました")
                    st.rerun()
                else:
                    st.error("既に登録されています")

        # サイドバーの参加者リスト表示
        if st.session_state.participants:
            st.subheader("📋 参加者一覧")

            for i, participant in enumerate(st.session_state.participants):
                col1, col2 = st.columns([3, 1])
                with col1:
                    # 既に選択された人は取り消し線
                    if participant not in st.session_state.remaining_participants:
                        st.markdown(f"~~{participant}~~ ✅")
                    else:
                        st.write(participant)
                with col2:
                    if st.button("", key=f"delete_{i}", icon=":material/delete:", help="削除"):
                        st.session_state.participants.remove(participant)
                        if participant in st.session_state.remaining_participants:
                            st.session_state.remaining_participants.remove(participant)
                        # 発表順からも削除
                        if participant in st.session_state.selected_order:
                            st.session_state.selected_order.remove(participant)
                        st.rerun()

    # メインエリア
    if st.session_state.participants:
        # ルーレット機能
        st.header("🎲 ルーレット")

        if st.session_state.remaining_participants:
            col1, col2 = st.columns(2)

            with col1:
                if st.button("🎯 次の発表者を決める", type="primary", use_container_width=True):
                    # ルーレットアニメーション効果
                    placeholder = st.empty()

                    for _ in range(10):  # アニメーション回数
                        random_name = random.choice(st.session_state.remaining_participants)
                        placeholder.markdown(f"### 🎲 {random_name}")
                        time.sleep(0.1)

                    # 最終選択
                    selected = random.choice(st.session_state.remaining_participants)
                    st.session_state.selected_order.append(selected)
                    st.session_state.remaining_participants.remove(selected)

                    placeholder.markdown(f"### 🎉 **{selected}** さんの番です")
                    st.balloons()
                    st.rerun()

            with col2:
                if st.button("🔄 リセット", use_container_width=True):
                    st.session_state.selected_order = []
                    st.session_state.remaining_participants = st.session_state.participants.copy()
                    st.rerun()

        else:
            if st.session_state.selected_order:
                st.success("🎊 全員の発表順が決まりました")
                if st.button("🔄 もう一度やり直す"):
                    st.session_state.selected_order = []
                    st.session_state.remaining_participants = st.session_state.participants.copy()
                    st.rerun()
            else:
                st.warning("参加者を追加してください")

        # 発表順表示
        if st.session_state.selected_order:
            st.header("📝 発表順")
            for i, name in enumerate(st.session_state.selected_order, 1):
                st.markdown(f"**{i}番目**: {name}")

    else:
        st.info("サイドバーから参加者の名前を追加してください")


if __name__ == "__main__":
    main()

import streamlit as st
from modules.ai_handler import configure_ai

class AICoaching:
    @staticmethod
    def render_ui():
        st.subheader("🤖 Gia sư Tiếng Anh AI")
        st.caption("Hãy hỏi tôi bất cứ điều gì về lộ trình học tập, cấu trúc ngữ pháp, hoặc cách nâng trình IELTS của bạn!")
        
        # Lấy model AI
        model = configure_ai()
        if not model:
            st.error("Lỗi cấu hình AI! Vui lòng kiểm tra API Key.")
            return

        # Khởi tạo lịch sử chat trong session_state nếu chưa có
        if "coaching_messages" not in st.session_state:
            st.session_state.coaching_messages = [
                {"role": "assistant", "content": "Chào bạn! Mình là Gia sư IELTS AI của Lexi. Bạn đang gặp khó khăn gì trong việc học tiếng Anh, hay muốn lên lộ trình học tập để đạt mục tiêu?"}
            ]

        # Hiển thị lại các tin nhắn cũ
        for message in st.session_state.coaching_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Nhận tin nhắn mới từ người dùng
        if prompt := st.chat_input("Nhập câu hỏi, ví dụ: 'Làm sao để tăng điểm Reading trong 1 tháng?'"):
            # Ghi nhận tin nhắn người dùng
            st.session_state.coaching_messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Gọi Gemini AI để xử lý
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                message_placeholder.markdown("Gia sư đang phân tích và gõ câu trả lời... ⏳")
                
                # Tạo system instruction kết hợp lịch sử chat
                full_prompt = (
                    "Bạn là một giảng viên IELTS xuất sắc (Band 9.0) và chuyên gia tư vấn lộ trình học tiếng Anh tâm lý, nhiệt tình. "
                    "Hãy trả lời câu hỏi dưới đây của học viên bằng tiếng Việt thân thiện, rõ ràng, dễ hiểu. "
                    "Phân tích điểm mạnh, điểm yếu và đưa ra lời khuyên hoặc lộ trình học chi tiết nếu được yêu cầu.\n\n"
                )
                for msg in st.session_state.coaching_messages[:-1]: 
                    full_prompt += f"{'Học viên' if msg['role'] == 'user' else 'Gia sư'}: {msg['content']}\n"
                full_prompt += f"Học viên: {prompt}\nGia sư:"

                try:
                    response = model.generate_content(full_prompt)
                    bot_reply = response.text
                    message_placeholder.markdown(bot_reply)
                    
                    # Lưu tin nhắn của bot vào lịch sử
                    st.session_state.coaching_messages.append({"role": "assistant", "content": bot_reply})
                except Exception as e:
                    message_placeholder.error(f"Xin lỗi, gia sư đang bị gián đoạn kết nối do lỗi: {str(e)}")

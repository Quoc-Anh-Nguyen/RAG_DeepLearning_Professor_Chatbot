# Dữ liệu chuỗi và RNN

Dữ liệu chuỗi có thứ tự: văn bản, tín hiệu thời gian, âm thanh hoặc chuỗi sự kiện. Mạng nơ-ron hồi quy (Recurrent Neural Network, RNN) cập nhật trạng thái ẩn theo từng bước: h_t = f(W_x x_t + W_h h_(t-1) + b). Trạng thái truyền thông tin từ quá khứ; cùng bộ trọng số được dùng ở mỗi bước nên mô hình xử lý chuỗi có độ dài thay đổi.

# Giới hạn của RNN thường

Khi lan truyền ngược qua nhiều bước thời gian (backpropagation through time), gradient là tích của nhiều Jacobian. Gradient có thể biến mất hoặc bùng nổ, khiến RNN khó học phụ thuộc dài hạn. Việc tính toán theo bước thời gian cũng hạn chế song song hóa trong huấn luyện.

# LSTM và GRU

Long Short-Term Memory (LSTM) thêm trạng thái ô (cell state) cùng các cổng input, forget và output để điều tiết việc ghi, giữ và đọc thông tin. Cấu trúc cổng tạo đường truyền gradient thuận lợi hơn RNN thường, nhưng không bảo đảm mọi phụ thuộc dài hạn đều được học.

Gated Recurrent Unit (GRU) dùng cấu trúc gọn hơn, thường mô tả qua cổng update và reset, không có cell state riêng. LSTM và GRU là baseline hữu ích cho chuỗi vừa/ngắn, dữ liệu hạn chế hoặc nơi cần suy luận tuần tự gọn; lựa chọn thực tế nên dựa trên benchmark của chính tác vụ.

# Từ RNN đến Transformer và State Space Models

Transformer dùng self-attention để tương tác trực tiếp giữa các vị trí và cho phép tính song song tốt khi huấn luyện. Attention chuẩn có chi phí bộ nhớ/tính toán tăng bậc hai theo chiều dài chuỗi, dù có nhiều biến thể hiệu quả hơn.

Structured State Space Models (SSM) biểu diễn trạng thái động và được thiết kế cho xử lý chuỗi dài. S4 khai thác cấu trúc toán học để tính toán hiệu quả. Mamba đưa cơ chế chọn lọc phụ thuộc đầu vào vào SSM; paper gốc báo cáo hiệu quả trên các benchmark và quy mô được nghiên cứu. Đây là hướng nghiên cứu đáng học tiếp, không phải kết luận rằng Mamba luôn thay Transformer.

Một bản đồ học tập hữu ích là: RNN/LSTM/GRU để hiểu recurrence và bộ nhớ; Transformer để hiểu attention và pretraining hiện đại; S4/Mamba để tìm hiểu recurrence có cấu trúc và hiệu quả chuỗi dài. So sánh công bằng cần cùng dữ liệu, split, ngân sách tham số/compute, metric và quy trình tuning.

# Tài liệu tham khảo

- Hochreiter & Schmidhuber, Long Short-Term Memory (1997): https://doi.org/10.1162/neco.1997.9.8.1735
- Cho et al., Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation (GRU, 2014): https://arxiv.org/abs/1406.1078
- Vaswani et al., Attention Is All You Need (2017): https://arxiv.org/abs/1706.03762
- Gu et al., Efficiently Modeling Long Sequences with Structured State Spaces (S4, 2021): https://arxiv.org/abs/2111.00396
- Gu & Dao, Mamba: Linear-Time Sequence Modeling with Selective State Spaces (2023): https://arxiv.org/abs/2312.00752
- Somvanshi et al., From S4 to Mamba: A Comprehensive Survey on Structured State Space Models (2025): https://arxiv.org/abs/2503.18970

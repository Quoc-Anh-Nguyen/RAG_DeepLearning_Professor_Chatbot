# CNN: từ trực giác đến phép tích chập

Mạng nơ-ron tích chập (Convolutional Neural Network, CNN) khai thác cấu trúc lân cận của ảnh. Thay vì nối mọi pixel với mọi neuron, convolution áp dụng cùng một kernel lên nhiều vị trí. Chia sẻ trọng số giúp giảm số tham số và tạo tính tương đương tịnh tiến (translation equivariance): dịch mẫu đầu vào thường làm dịch vị trí phản hồi.

Với đầu vào có chiều cao H, rộng W, C_in kênh, kernel K_h × K_w và C_out bộ lọc, số phép nhân cộng gần đúng cho một lớp convolution stride 1 là H_out × W_out × C_out × K_h × K_w × C_in. Padding, stride và dilation điều chỉnh kích thước không gian và receptive field.

# Các khối CNN phổ biến

Pooling giảm độ phân giải không gian và tăng tính bất biến với dịch chuyển nhỏ, nhưng làm mất thông tin vị trí. Các CNN hiện đại thường dùng convolution stride hoặc giảm kích thước theo stage. Batch normalization chuẩn hóa activation theo batch; residual connection cộng đầu vào khối với đầu ra biến đổi, giúp tối ưu mạng sâu hơn.

LeNet minh họa CNN sớm cho chữ số. AlexNet đưa convolutional network quy mô lớn vào ImageNet năm 2012, cùng GPU và ReLU. VGG cho thấy các convolution 3×3 xếp chồng có thể tạo mạng sâu. GoogLeNet/Inception dùng nhiều nhánh kernel. ResNet dùng skip connection để giảm khó khăn tối ưu hóa mạng sâu.

# CNN hiện đại và hướng nghiên cứu

ConvNeXt hiện đại hóa thiết kế ConvNet bằng cách tiếp thu một số thực hành huấn luyện và block phổ biến trong Vision Transformer, đồng thời giữ convolution làm toán tử chính. ConvNeXt V2 kết hợp masked autoencoder với Global Response Normalization trong thiết kế ConvNet.

Các hướng đáng theo dõi gồm thiết kế CNN hiệu quả (MobileNet/EfficientNet), self-supervised và masked image modeling, transfer learning/foundation vision models, mô hình lai CNN–attention, độ bền trước dịch chuyển miền, và chi phí suy luận. Vision Transformer (ViT) là họ đối chiếu quan trọng: chia ảnh thành patch và dùng self-attention; không nên mặc định nó luôn tốt hơn CNN—kết quả phụ thuộc dữ liệu, pretraining, compute và tác vụ.

# Tài liệu tham khảo

- LeCun et al., Gradient-Based Learning Applied to Document Recognition (1998): http://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf
- Krizhevsky et al., ImageNet Classification with Deep Convolutional Neural Networks (2012): https://doi.org/10.1145/3065386
- He et al., Deep Residual Learning for Image Recognition (2015): https://arxiv.org/abs/1512.03385
- Liu et al., A ConvNet for the 2020s (ConvNeXt, 2022): https://arxiv.org/abs/2201.03545
- Woo et al., ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders (2023): https://arxiv.org/abs/2301.00808
- Dosovitskiy et al., An Image is Worth 16x16 Words (ViT, 2020): https://arxiv.org/abs/2010.11929

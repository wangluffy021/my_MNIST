# MNIST手写数字识别系统

这是一个基于卷积神经网络(CNN)的手写数字识别系统，使用TensorFlow和Flask构建。

## 功能特性

- 基于CNN的MNIST手写数字识别模型
- Web前端界面，支持手写输入
- Flask后端API服务
- 模型训练和预测功能

## 项目结构

```
my_MNIST/
├── app.py              # Flask后端应用
├── train.py            # 模型训练脚本
├── requirements.txt    # 项目依赖
├── mnist_model.h5      # 训练好的模型文件
├── static/
│   ├── index.html      # 前端主页面
│   ├── style.css       # 样式文件
│   └── script.js       # 前端JavaScript逻辑
└── README.md
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

1. **训练模型**（如果还没有训练好的模型）：
   ```bash
   python train.py
   ```

2. **启动服务器**：
   ```bash
   python app.py
   ```

3. **访问应用**：
   打开浏览器访问 `http://localhost:5001`

## 功能说明

- **手写输入**：在画布上用鼠标或触摸屏手写数字
- **清空画布**：点击"清空画布"按钮清除当前绘制内容
- **识别数字**：点击"识别数字"按钮进行数字识别
- **训练模型**：点击"训练模型"按钮重新训练模型

## API接口

- `POST /predict` - 数字识别接口
- `POST /train` - 模型训练接口

## 技术栈

- **后端**：Python, Flask, TensorFlow
- **前端**：HTML, CSS, JavaScript, Canvas
- **模型**：卷积神经网络(CNN)

## 模型架构

CNN模型包含以下层：
- 3个卷积层
- 2个池化层
- 1个全连接层
- Dropout层防止过拟合

## 注意事项

1. 首次使用需要先训练模型
2. 服务器默认运行在5001端口
3. 前端界面支持鼠标和触摸操作
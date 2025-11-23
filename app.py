import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Disable TensorFlow logging

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import numpy as np
from PIL import Image
import io
import tensorflow as tf
import base64
import re

# 禁用GPU（如果需要）
# tf.config.set_visible_devices([], 'GPU')

app = Flask(__name__)
CORS(app)

# 全局变量存储模型
model = None

def load_model():
    """加载训练好的模型"""
    global model
    try:
        model = tf.keras.models.load_model('mnist_model.h5')
        print("模型加载成功")
    except Exception as e:
        print(f"模型加载失败: {e}")
        model = None

def preprocess_image(image_data):
    """预处理图像数据"""
    # 移除base64头部信息
    if image_data.startswith('data:image'):
        image_data = re.sub('^data:image/.+;base64,', '', image_data)
    
    # 解码base64数据
    image_bytes = base64.b64decode(image_data)
    
    # 创建图像对象
    image = Image.open(io.BytesIO(image_bytes)).convert('L')  # 转换为灰度图
    
    # 调整大小为28x28像素
    image = image.resize((28, 28))
    
    # 转换为numpy数组并归一化
    image_array = np.array(image)
    image_array = 255 - image_array  # 反转颜色（黑色背景变为白色）
    image_array = image_array.astype('float32') / 255.0
    
    # 重塑为模型期望的形状 (1, 28, 28, 1)
    image_array = image_array.reshape(1, 28, 28, 1)
    
    return image_array

@app.route('/')
def index():
    """返回主页面"""
    return send_from_directory('static', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """预测手写数字"""
    global model
    
    if model is None:
        return jsonify({'error': '模型未加载'}), 500
    
    try:
        data = request.get_json()
        image_data = data['image']
        
        # 预处理图像
        processed_image = preprocess_image(image_data)
        
        # 进行预测
        predictions = model.predict(processed_image)
        predicted_digit = int(np.argmax(predictions[0]))
        confidence = float(np.max(predictions[0]))
        
        return jsonify({
            'digit': predicted_digit,
            'confidence': confidence
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/train', methods=['POST'])
def train_model():
    """训练模型"""
    try:
        # 导入训练函数
        from train import train_mnist_model
        model_path = train_mnist_model()
        load_model()  # 重新加载训练好的模型
        return jsonify({'message': '模型训练完成', 'model_path': model_path})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/style.css')
def send_css():
    """提供CSS文件"""
    return send_from_directory('static', 'style.css')

@app.route('/script.js')
def send_js():
    """提供JavaScript文件"""
    return send_from_directory('static', 'script.js')

if __name__ == '__main__':
    # 在启动时加载模型
    load_model()
    app.run(debug=True, host='0.0.0.0', port=5001)
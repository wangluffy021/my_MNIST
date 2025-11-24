import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np

def load_and_preprocess_data():
    """加载和预处理MNIST数据集"""
    # 加载MNIST数据集
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
    
    # 数据预处理
    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0
    
    # 重塑数据以适应CNN输入 (samples, height, width, channels)
    x_train = x_train.reshape(-1, 28, 28, 1)
    x_test = x_test.reshape(-1, 28, 28, 1)
    
    # 将标签转换为分类one-hot编码
    y_train = keras.utils.to_categorical(y_train, 10)
    y_test = keras.utils.to_categorical(y_test, 10)
    
    return (x_train, y_train), (x_test, y_test)

def create_cnn_model():
    """创建CNN模型"""
    model = keras.Sequential([
        # 第一个卷积层及第一个池化层（最大池化））
        layers.Conv2D(64, (3, 3), activation='relu', input_shape=(28, 28, 1)),
        layers.MaxPooling2D((2, 2)),
        
        # 第二个卷积层及第二个池化层（最大池化））
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        
        # 第三个卷积层
        layers.Conv2D(64, (3, 3), activation='relu'),
        
        # 展平层
        layers.Flatten(),
        
        # 全连接层
        layers.Dense(64, activation='relu'),
        layers.Dropout(0.5),  # 防止过拟合
        
        # 输出层 (10个类别的分类)
        layers.Dense(10, activation='softmax')
    ])
    
    return model

def train_mnist_model():
    """训练MNIST模型"""
    # 加载数据
    (x_train, y_train), (x_test, y_test) = load_and_preprocess_data()
    
    # 创建模型
    model = create_cnn_model()
    
    # 编译模型
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # 打印模型结构
    model.summary()
    
    # 训练模型
    history = model.fit(
        x_train, y_train,
        batch_size=128,
        epochs=20,
        validation_data=(x_test, y_test),
        verbose=1
    )
    
    # 评估模型
    test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
    print(f"测试准确率: {test_accuracy:.4f}")
    
    # 保存模型
    model.save('mnist_model.h5')
    print("模型已保存为 mnist_model.h5")
    
    return 'mnist_model.h5'

if __name__ == "__main__":
    train_mnist_model()
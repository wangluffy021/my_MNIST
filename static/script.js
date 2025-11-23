class DigitRecognizer {
    constructor() {
        this.canvas = document.getElementById('canvas');
        this.ctx = this.canvas.getContext('2d');
        this.isDrawing = false;
        this.lastX = 0;
        this.lastY = 0;
        
        this.initializeCanvas();
        this.setupEventListeners();
    }
    
    initializeCanvas() {
        // 设置canvas背景为白色
        this.ctx.fillStyle = 'white';
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
        
        // 设置绘图样式
        this.ctx.strokeStyle = 'black';
        this.ctx.lineWidth = 15;
        this.ctx.lineCap = 'round';
        this.ctx.lineJoin = 'round';
    }
    
    setupEventListeners() {
        // 鼠标事件
        this.canvas.addEventListener('mousedown', (e) => this.startDrawing(e));
        this.canvas.addEventListener('mousemove', (e) => this.draw(e));
        this.canvas.addEventListener('mouseup', () => this.stopDrawing());
        this.canvas.addEventListener('mouseout', () => this.stopDrawing());
        
        // 触摸事件（移动端支持）
        this.canvas.addEventListener('touchstart', (e) => {
            e.preventDefault();
            const touch = e.touches[0];
            const mouseEvent = new MouseEvent('mousedown', {
                clientX: touch.clientX,
                clientY: touch.clientY
            });
            this.canvas.dispatchEvent(mouseEvent);
        });
        
        this.canvas.addEventListener('touchmove', (e) => {
            e.preventDefault();
            const touch = e.touches[0];
            const mouseEvent = new MouseEvent('mousemove', {
                clientX: touch.clientX,
                clientY: touch.clientY
            });
            this.canvas.dispatchEvent(mouseEvent);
        });
        
        this.canvas.addEventListener('touchend', (e) => {
            e.preventDefault();
            const mouseEvent = new MouseEvent('mouseup', {});
            this.canvas.dispatchEvent(mouseEvent);
        });
        
        // 按钮事件
        document.getElementById('clearBtn').addEventListener('click', () => this.clearCanvas());
        document.getElementById('predictBtn').addEventListener('click', () => this.predictDigit());
        document.getElementById('trainBtn').addEventListener('click', () => this.trainModel());
    }
    
    getPosition(e) {
        const rect = this.canvas.getBoundingClientRect();
        return {
            x: e.clientX - rect.left,
            y: e.clientY - rect.top
        };
    }
    
    startDrawing(e) {
        this.isDrawing = true;
        const pos = this.getPosition(e);
        this.lastX = pos.x;
        this.lastY = pos.y;
    }
    
    draw(e) {
        if (!this.isDrawing) return;
        
        const pos = this.getPosition(e);
        
        this.ctx.beginPath();
        this.ctx.moveTo(this.lastX, this.lastY);
        this.ctx.lineTo(pos.x, pos.y);
        this.ctx.stroke();
        
        this.lastX = pos.x;
        this.lastY = pos.y;
    }
    
    stopDrawing() {
        this.isDrawing = false;
    }
    
    clearCanvas() {
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
        this.initializeCanvas();
        document.getElementById('result').innerHTML = '';
        document.querySelector('.error').style.display = 'none';
    }
    
    getCanvasData() {
        return this.canvas.toDataURL('image/png');
    }
    
    async predictDigit() {
        const loadingElement = document.querySelector('.loading');
        const resultElement = document.getElementById('result');
        const errorElement = document.querySelector('.error');
        
        // 显示加载状态
        loadingElement.style.display = 'block';
        resultElement.innerHTML = '';
        errorElement.style.display = 'none';
        
        try {
            const imageData = this.getCanvasData();
            
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ image: imageData })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                resultElement.innerHTML = `
                    <div class="prediction">预测数字: ${data.digit}</div>
                    <div class="confidence">置信度: ${(data.confidence * 100).toFixed(2)}%</div>
                `;
            } else {
                throw new Error(data.error || '预测失败');
            }
        } catch (error) {
            errorElement.textContent = `错误: ${error.message}`;
            errorElement.style.display = 'block';
        } finally {
            loadingElement.style.display = 'none';
        }
    }
    
    async trainModel() {
        const loadingElement = document.querySelector('.loading');
        const resultElement = document.getElementById('result');
        const errorElement = document.querySelector('.error');
        
        // 显示加载状态
        loadingElement.textContent = '正在训练模型，请稍候...';
        loadingElement.style.display = 'block';
        resultElement.innerHTML = '';
        errorElement.style.display = 'none';
        
        try {
            const response = await fetch('/train', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            const data = await response.json();
            
            if (response.ok) {
                resultElement.innerHTML = `<div class="prediction">${data.message}</div>`;
            } else {
                throw new Error(data.error || '训练失败');
            }
        } catch (error) {
            errorElement.textContent = `错误: ${error.message}`;
            errorElement.style.display = 'block';
        } finally {
            loadingElement.style.display = 'none';
        }
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    new DigitRecognizer();
});
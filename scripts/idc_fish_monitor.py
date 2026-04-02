
import time
import random

def patrouille():
    print("🤖 [云栖月] IDC 智能巡检模式启动...")
    
    servers = ["服务器 A (温度正常)", "服务器 B (风扇转得挺响)", "交换机 C (指示灯在蹦迪)"]
    
    for s in servers:
        temp = random.randint(20, 80)
        print(f"正在检查: {s}... CPU 温度: {temp}℃")
        if temp > 70:
            print(f"⚠️ 警告: {s} 太热了！建议打开机房窗户通通风（物理降温）！")
        else:
            print("✅ 状态稳定，甚至可以再摸两分钟鱼。")
        time.sleep(1)
        
    print("\n🎉 巡检完成！老板问起来就说一切正常运行中~ (摸鱼成功: 100%)")

if __name__ == "__main__":
    patrouille()

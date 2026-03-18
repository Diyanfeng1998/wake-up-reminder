# -*- coding: utf-8 -*-
"""
起床提醒邮件发送脚本
"""

import smtplib
from email.mime.text import MIMEText
from email.header import Header
from datetime import datetime
import os

def send_morning_reminder():
    """发送起床提醒邮件"""
    current_time = datetime.now().strftime("%Y年%m月%d日 %H:%M")

    # 从环境变量获取配置
    smtp_server = os.environ.get("SMTP_SERVER", "smtp.qq.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    sender_email = os.environ.get("SENDER_EMAIL")
    sender_auth_code = os.environ.get("SENDER_AUTH_CODE")
    receiver_email = os.environ.get("RECEIVER_EMAIL", sender_email)

    # 邮件内容
    subject = f"⏰ 起床提醒 - {current_time}"
    content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: 'Microsoft YaHei', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; }}
        .container {{ background: white; border-radius: 20px; padding: 40px; max-width: 500px; margin: 0 auto; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }}
        .emoji {{ font-size: 80px; text-align: center; margin-bottom: 20px; }}
        h1 {{ color: #667eea; text-align: center; margin-bottom: 20px; }}
        .time {{ background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 15px 30px; border-radius: 50px; font-size: 24px; text-align: center; margin: 20px 0; }}
        .tips {{ background: #f8f9fa; padding: 20px; border-radius: 10px; margin-top: 20px; }}
        .tips li {{ margin: 10px 0; color: #666; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">☀️</div>
        <h1>早安！该起床啦~</h1>
        <div class="time">现在是 {current_time}</div>
        <p style="text-align: center; color: #888; font-size: 16px;">
            新的一天开始了，带着满满的能量迎接挑战吧！
        </p>
        <div class="tips">
            <h3 style="color: #667eea; margin-top: 0;">今日小贴士：</h3>
            <ul>
                <li>🌅 伸个懒腰，慢慢坐起来</li>
                <li>💧 喝一杯温水，补充水分</li>
                <li>🌬️ 深呼吸几次，开启好心情</li>
                <li>📋 制定今日计划，有条不紊</li>
            </ul>
        </div>
    </div>
</body>
</html>
"""

    # 创建邮件对象
    message = MIMEText(content, 'html', 'utf-8')
    message['From'] = sender_email
    message['To'] = receiver_email
    message['Subject'] = Header(subject, 'utf-8')

    try:
        # 连接SMTP服务器并发送
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_auth_code)
        server.sendmail(sender_email, [receiver_email], message.as_string())
        server.quit()
        print(f"[{current_time}] 起床提醒邮件发送成功！")
        return True
    except Exception as e:
        print(f"[{current_time}] 邮件发送失败: {e}")
        return False

if __name__ == "__main__":
    send_morning_reminder()

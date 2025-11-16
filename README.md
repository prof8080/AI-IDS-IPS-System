# AI-Based IDS/IPS System

نظام كشف ومنع التسلل (IDS/IPS) المعتمد على الذكاء الاصطناعي.

## 🌟 المميزات

*   **كشف متقدم:** يستخدم نماذج تعلم عميق (DNN) لكشف الهجمات المعروفة وغير المعروفة.
*   **معالجة في الوقت الحقيقي:** يلتقط ويحلل حزم الشبكة باستخدام Scapy و FastAPI.
*   **واجهة مستخدم حديثة:** لوحة تحكم تفاعلية مبنية باستخدام React و Tailwind CSS.
*   **قابلية التوسع:** بنية Microservices مع Docker و Docker Compose.

## 🏗️ البنية المعمارية

يتكون النظام من المكونات الرئيسية التالية:

1.  **الواجهة الخلفية (Backend):** مبنية بـ **FastAPI**، وتتضمن خدمات التقاط الحزم، المعالجة المسبقة، ومحرك الكشف (ML/DL).
2.  **محرك الكشف (Detection Engine):** يستخدم **TensorFlow/Keras** لتدريب ونشر نموذج DNN.
3.  **قاعدة البيانات (Database):** **MongoDB** لتخزين التنبيهات والإحصائيات.
4.  **الواجهة الأمامية (Frontend):** لوحة تحكم مبنية بـ **React** و **Tailwind CSS** لعرض الإحصائيات والتنبيهات.

## 🚀 كيفية التشغيل

### المتطلبات

*   Docker و Docker Compose
*   Python 3.x (للتدريب الأولي)
*   Node.js و npm (لتطوير الواجهة الأمامية)

### 1\. الإعداد الأولي (تدريب النموذج)

للتشغيل الكامل، يجب تدريب النموذج أولاً.

1.  **إنشاء هيكل الملفات:**
    ```bash
    mkdir -p data/raw ml_models
    # ضع ملف بيانات التدريب (مثل cicids2017_sample.csv) في data/raw/
    ```
2.  **تثبيت المتطلبات (خارج Docker):**
    ```bash
    cd backend
    pip install -r requirements.txt
    ```
3.  **تشغيل سكريبت التدريب:**
    *   **ملاحظة:** يجب تعديل مسار ملف البيانات في `backend/app/services/detection_engine.py` و `backend/app/services/preprocessing.py` ليتناسب مع ملف البيانات الفعلي لديك.
    *   يمكنك تشغيل جزء التدريب يدويًا في بيئة Python:
        ```python
        from backend.app.services.detection_engine import DetectionEngine
        engine = DetectionEngine()
        # تأكد من وجود ملف cicids2017_sample.csv في data/raw/
        engine.train_model(data_path='../data/raw/cicids2017_sample.csv') 
        ```
    *   سيتم حفظ النموذج (`trained_model.h5`) والـ Scaler (`scaler.pkl`) في مجلد `ml_models/`.

### 2\. التشغيل باستخدام Docker Compose

بعد تدريب النموذج، يمكنك تشغيل النظام بالكامل:

1.  **العودة إلى الجذر:**
    ```bash
    cd .. # العودة إلى ai-ids-ips-system/
    ```
2.  **تشغيل الحاويات:**
    ```bash
    sudo docker-compose up --build -d
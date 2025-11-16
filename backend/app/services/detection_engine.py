# backend/app/services/detection_engine.py
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from backend.app.services.preprocessing import Preprocessor
import numpy as np
import os

class DetectionEngine:
    def __init__(self, model_path='ml_models/trained_model.h5', preprocessor=None):
        self.model_path = model_path
        self.model = None
        self.preprocessor = preprocessor if preprocessor else Preprocessor()
        self.classes = None
        self._load_model()

    def _load_model(self):
        if os.path.exists(self.model_path):
            self.model = tf.keras.models.load_model(self.model_path)
            print(f"Loaded model from {self.model_path}")
        else:
            print("Model not found. Will be trained and saved.")

    def _build_dl_model(self, input_shape, num_classes):
        """بناء نموذج شبكة عصبية عميقة (Deep Learning)"""
        model = Sequential([
            Dense(128, activation='relu', input_shape=(input_shape,)),
            Dropout(0.2),
            Dense(64, activation='relu'),
            Dropout(0.2),
            Dense(num_classes, activation='softmax')
        ])
        model.compile(optimizer='adam',
                      loss='sparse_categorical_crossentropy',
                      metrics=['accuracy'])
        return model

    def train_model(self, data_path='data/raw/cicids2017_sample.csv', target_column='Label'):
        """تدريب النموذج وحفظه"""
        print("Starting model training...")
        
        # 1. تحميل ومعالجة البيانات
        df = self.preprocessor.load_data(data_path)
        X, y_encoded, self.classes = self.preprocessor.preprocess_for_training(df, target_column)
        
        # 2. تقسيم البيانات
        X_train, X_test, y_train, y_test = train_test_split(X.values, y_encoded, test_size=0.2, random_state=42)
        
        # 3. بناء وتدريب النموذج
        input_shape = X_train.shape[1]
        num_classes = len(self.classes)
        self.model = self._build_dl_model(input_shape, num_classes)
        
        history = self.model.fit(X_train, y_train, epochs=10, batch_size=32, validation_split=0.1, verbose=0)
        
        # 4. تقييم النموذج
        loss, accuracy = self.model.evaluate(X_test, y_test, verbose=0)
        print(f"Test Accuracy: {accuracy*100:.2f}%")
        
        # 5. حفظ النموذج
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        self.model.save(self.model_path)
        print(f"Model saved to {self.model_path}")
        
        # تقرير التصنيف
        y_pred = np.argmax(self.model.predict(X_test, verbose=0), axis=1)
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=self.classes))
        
        return accuracy

    def predict(self, packet_df):
        """التنبؤ بنوع الهجوم لحزمة واحدة أو مجموعة حزم"""
        if self.model is None:
            raise ValueError("Model not loaded. Must train the model first or load a pre-trained model.")
            
        # 1. المعالجة المسبقة
        X_processed = self.preprocessor.preprocess_for_prediction(packet_df)
        
        # 2. التنبؤ
        predictions = self.model.predict(X_processed.values, verbose=0)
        predicted_classes_indices = np.argmax(predictions, axis=1)
        
        # 3. فك ترميز التنبؤات
        if self.classes is None:
            # محاولة تحميل الفئات من الـ preprocessor إذا لم تكن محملة
            # هذا يتطلب أن يكون الـ preprocessor قد تم تدريبه مسبقًا
            # في بيئة الإنتاج، يجب أن يتم حفظ وتحميل الـ classes بشكل منفصل
            # لغرض هذا المثال، سنفترض أننا نعرف الفئات أو سنستخدم مؤشرات
            return predicted_classes_indices
        
        predicted_classes = [self.classes[i] for i in predicted_classes_indices]
        
        return predicted_classes

# مثال للاستخدام (للتجربة فقط)
if __name__ == "__main__":
    # engine = DetectionEngine()
    # engine.train_model()
    pass
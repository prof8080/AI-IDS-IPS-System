# backend/app/services/preprocessing.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import numpy as np
import joblib
import os

class Preprocessor:
    def __init__(self, scaler_path='ml_models/scaler.pkl'):
        self.scaler_path = scaler_path
        self.scaler = None
        self.label_encoder = LabelEncoder()
        self._load_scaler()

    def _load_scaler(self):
        if os.path.exists(self.scaler_path):
            self.scaler = joblib.load(self.scaler_path)
            print(f"Loaded scaler from {self.scaler_path}")
        else:
            print("Scaler not found. Will be fitted and saved during training.")

    def _save_scaler(self, scaler):
        os.makedirs(os.path.dirname(self.scaler_path), exist_ok=True)
        joblib.dump(scaler, self.scaler_path)
        print(f"Saved scaler to {self.scaler_path}")

    def load_data(self, file_path):
        """تحميل مجموعة البيانات (مثال: CIC-IDS-2017)"""
        # يجب أن يتم تنظيف أسماء الأعمدة مسبقًا
        df = pd.read_csv(file_path)
        # تنظيف أسماء الأعمدة (إزالة المسافات والرموز الخاصة)
        df.columns = [col.strip().replace(' ', '_').replace('/', '_') for col in df.columns]
        return df

    def feature_engineering(self, df):
        """هندسة الميزات الأساسية"""
        # مثال على هندسة الميزات: تحويل البروتوكول إلى رقمي
        if 'Protocol' in df.columns:
            df['Protocol_Encoded'] = df['Protocol'].astype('category').cat.codes
            df = df.drop('Protocol', axis=1, errors='ignore')
        
        # تحويل IP إلى رقمي (قد يكون معقدًا، نستخدم ترميز بسيط هنا)
        for col in ['Source_IP', 'Destination_IP']:
            if col in df.columns:
                df[col + '_Encoded'] = df[col].astype('category').cat.codes
                df = df.drop(col, axis=1, errors='ignore')

        # التعامل مع اللانهايات والقيم المفقودة
        df.replace([np.inf, -np.inf], np.nan, inplace=True)
        df.fillna(0, inplace=True)
        
        return df

    def preprocess_for_training(self, df, target_column='Label'):
        """المعالجة المسبقة لتدريب النموذج"""
        df = self.feature_engineering(df.copy())
        
        # فصل الميزات عن الهدف
        X = df.drop(target_column, axis=1, errors='ignore')
        y = df[target_column]
        
        # ترميز المتغير الهدف
        y_encoded = self.label_encoder.fit_transform(y)
        
        # تحديد الأعمدة الرقمية للقياس
        numeric_cols = X.select_dtypes(include=np.number).columns
        X_numeric = X[numeric_cols]
        
        # قياس البيانات (Scaling)
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X_numeric)
        X[numeric_cols] = X_scaled
        
        # حفظ الـ scaler
        self._save_scaler(self.scaler)
        
        return X, y_encoded, self.label_encoder.classes_

    def preprocess_for_prediction(self, df):
        """المعالجة المسبقة لحزمة واحدة أو مجموعة حزم للتنبؤ"""
        if self.scaler is None:
            raise ValueError("Scaler not loaded. Must train the model first or load a pre-trained scaler.")
            
        df = self.feature_engineering(df.copy())
        
        # تحديد الأعمدة الرقمية للقياس
        numeric_cols = df.select_dtypes(include=np.number).columns
        X_numeric = df[numeric_cols]
        
        # تطبيق الـ scaler
        X_scaled = self.scaler.transform(X_numeric)
        df[numeric_cols] = X_scaled
        
        return df

# مثال للاستخدام (للتجربة فقط)
if __name__ == "__main__":
    # يجب أن يكون لديك ملف بيانات هنا
    # try:
    #     preprocessor = Preprocessor()
    #     df = preprocessor.load_data('data/raw/cicids2017_sample.csv')
    #     X, y, classes = preprocessor.preprocess_for_training(df)
    #     print(X.head())
    #     print(classes)
    # except FileNotFoundError:
    #     print("Sample data file not found. Skipping preprocessing example.")
    pass
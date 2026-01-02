import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split
import numpy as np

# تحميل البيانات
df = pd.read_csv("emg_training.csv", header=None)
X = df.iloc[:, :5].values
y = df.iloc[:, 5].values

# تحويل Labels إلى one-hot
y_onehot = tf.keras.utils.to_categorical(y, num_classes=7)

# تقسيم البيانات
X_train, X_test, y_train, y_test = train_test_split(X, y_onehot, test_size=0.2)

# نموذج Neural Network صغير
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(5,)),
    tf.keras.layers.Dense(16, activation='relu'),
    tf.keras.layers.Dense(16, activation='relu'),
    tf.keras.layers.Dense(7, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# التدريب
model.fit(X_train, y_train, epochs=50, batch_size=16, validation_data=(X_test, y_test))

# تحويل النموذج إلى TFLite
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()
with open("emg_model.tflite", "wb") as f:
    f.write(tflite_model)

print("TFLite model saved as emg_model.tflite")

# to convert the model to labrary in ESP32 author kais mellod rhoma :)
# xxd -i emg_model.tflite > emg_model.h


# This is the ESP32 Code to controle fingers using tflite model (emg_model.h)
# This code in C++ language : auther : kais melod rhoma & ahmed mohammed albrrany

# #include <Arduino.h>
# #include <Servo.h>
# #include "emg_model.h"  // هذا ملف النموذج المحول إلى header من tflite

# #include "tensorflow/lite/micro/all_ops_resolver.h"
# #include "tensorflow/lite/micro/micro_interpreter.h"
# #include "tensorflow/lite/schema/schema_generated.h"
# #include "tensorflow/lite/version.h"

# #define EMG1 34
# #define EMG2 35
# #define EMG3 32
# #define EMG4 33
# #define EMG5 25

# Servo fingers[5];
# int servoPins[5] = {14, 27, 26, 25, 33};

# // TinyML setup
# constexpr int kTensorArenaSize = 2*1024;
# uint8_t tensor_arena[kTensorArenaSize];

# const tflite::Model* model_tfl = tflite::GetModel(emg_model_tflite);
# tflite::AllOpsResolver resolver;
# tflite::MicroInterpreter interpreter(model_tfl, resolver, tensor_arena, kTensorArenaSize);
# TfLiteTensor* input = nullptr;
# TfLiteTensor* output = nullptr;

# void setup() {
#   Serial.begin(115200);
#   for(int i=0;i<5;i++) fingers[i].attach(servoPins[i]);

#   if(interpreter.AllocateTensors() != kTfLiteOk) {
#     Serial.println("Failed to allocate tensors");
#     while(1);
#   }

#   input = interpreter.input(0);
#   output = interpreter.output(0);
#   Serial.println("ESP32 TinyML ready");
# }

# void loop() {
#   // قراءة EMG
#   input->data.f[0] = analogRead(EMG1);
#   input->data.f[1] = analogRead(EMG2);
#   input->data.f[2] = analogRead(EMG3);
#   input->data.f[3] = analogRead(EMG4);
#   input->data.f[4] = analogRead(EMG5);

#   // تنبؤ
#   if(interpreter.Invoke() != kTfLiteOk){
#     Serial.println("Invoke failed");
#     return;
#   }

#   int predicted = 0;
#   float max_val = output->data.f[0];
#   for(int i=1;i<7;i++){
#     if(output->data.f[i] > max_val){
#       max_val = output->data.f[i];
#       predicted = i;
#     }
#   }

#   // تحريك اليد
#   for(int i=0;i<5;i++) fingers[i].write(0); // فتح اليد
#   if(predicted>=1 && predicted<=5) fingers[predicted-1].write(90); // إصبع محدد
#   if(predicted==6) for(int i=0;i<5;i++) fingers[i].write(90); // قبضة كاملة

#   delay(50); // 20 Hz
# }


import tensorflow as tf

# если у вас .h5
model = tf.keras.models.load_model('/home/user/dir/programming/python/Yaroslava/AmmoDetectorML/bkp_models/army_resnet50_1err_5correct/model.keras')
# (лучше сохранить ещё и в новом формате)
# model.save('/home/user/dir/programming/python/Yaroslava/AmmoDetectorML/saved_ammo_model/ammo_model.keras')

# Экспорт в TFLite
converter = tf.lite.TFLiteConverter.from_keras_model(model)
# Опционально: небольшая оптимизация (быстрее, размер меньше)
# converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()

with open('/home/user/dir/programming/python/Yaroslava/AmmoDetectorML/bkp_models/army_resnet50_1err_5correct/model.tflite', 'wb') as f:
    f.write(tflite_model)

print('Saved model.tflite')


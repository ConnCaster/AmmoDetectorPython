### Обучение
```bash
python3 AmmoDetectorML.py train --model resnet50 --finetune --unfreeze 30
```

### Распознавание
```bash
python3 AmmoDetectorML.py predict --predict-dir army_pics/test
```

### Конвертация модели keras -> TFL
```bash
python3 H5ToTFLightConverter.py
```


### Структура каталогов
- test (вложены директории с классами изображений - несколько картинок) 
- train (вложены директории с классами изображений - много картинок) 
- validation (вложены директории с классами изображений - несколько картинок) 
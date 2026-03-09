#!/usr/bin/env python3
"""
Скрипт для генерации/обновления сайта Анастасии Дар
Запустите: python generate.py
"""

import os
import shutil

def create_folder_structure():
    """Создаёт необходимую структуру папок"""
    folders = ['css', 'images']
    
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✅ Создана папка: {folder}")
    
    # Создаём placeholder для изображений
    image_placeholders = ['1.jpeg', '2.jpeg', '3.jpeg', '4.jpeg', '5.jpeg']
    
    for img in image_placeholders:
        img_path = f'images/{img}'
        if not os.path.exists(img_path):
            print(f"⚠️  Добавьте изображение: {img_path}")
    
    print("\n📁 Структура папок готова!")
    print("📸 Не забудьте добавить ваши изображения в папку images/")

def check_files():
    """Проверяет наличие всех необходимых файлов"""
    required_files = {
        'index.html': 'Главный HTML файл',
        'css/style.css': 'Файл стилей',
        'images/1.jpeg': 'Главное фото (Hero)',
        'images/2.jpeg': 'Фото 'Обо мне'',
        'images/3.jpeg': 'Фото 'Музыка'',
        'images/4.jpeg': 'Фото 'Имидж'',
        'images/5.jpeg': 'Фото 'Личное/Философия''
    }
    
    print("\n🔍 Проверка файлов:")
    all_good = True
    
    for file, description in required_files.items():
        if os.path.exists(file):
            print(f"✅ {file} - {description}")
        else:
            print(f"❌ {file} - {description} (ОТСУТСТВУЕТ)")
            all_good = False
    
    if all_good:
        print("\n🎉 Все файлы на месте! Сайт готов к загрузке на Netlify!")
    else:
        print("\n⚠️  Добавьте отсутствующие файлы перед загрузкой!")
    
    return all_good

def create_readme():
    """Создаёт инструкцию по развёртыванию"""
    readme_content = """# Сайт Анастасии Дар

## 🚀 Развёртывание на Netlify

1. Зарегистрируйтесь на [netlify.com](https://netlify.com)
2. Перетащите всю папку `anastasia-site` на [app.netlify.com/drop](https://app.netlify.com/drop)
3. Сайт будет опубликован мгновенно!

## 📁 Структура

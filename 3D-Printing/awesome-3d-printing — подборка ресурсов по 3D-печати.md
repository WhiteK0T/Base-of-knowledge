---
создал заметку: 2026-06-19T21:10:00
author: WhiteK0T
tags:
  - 3DPrinting
  - 3DПечать
  - Awesome
  - Reference
  - Catalog
Источник:
  - https://github.com/ad-si/awesome-3d-printing
  - https://t.me/open_source_friend/5673
---

# 🖨️ awesome-3d-printing — подборка ресурсов по 3D-печати

[**awesome-3d-printing**](https://github.com/ad-si/awesome-3d-printing) — курируемый «awesome»-список ресурсов по **3D-печати**: CAD-моделирование, слайсеры, прошивки, управляющий софт, форматы файлов, репозитории моделей, филаменты и сервисы печати — в одном месте. Автор — `ad-si`, лицензия **CC0-1.0** (общественное достояние), ~1.7k★, активно поддерживается.

> [!note] Что это и чего ждать
> Это **справочник-указатель ссылок**, а не туториал и не рейтинг. Внутри — **смесь бесплатного и коммерческого** софта; качество и актуальность пунктов разнятся. Используй как **отправную точку** «что вообще есть под задачу», а конкретный инструмент проверяй отдельно (цена, ОС, живость проекта).

## 📂 Что внутри (основные разделы)

| Раздел | О чём |
| :--- | :--- |
| **3D Printer Brands** | 40+ производителей (Bambu Lab, Prusa, Creality, Ultimaker…) |
| **CAD Tools** | моделирование: FreeCAD, Blender, OpenSCAD, Fusion 360, SolidWorks, SolveSpace, Tinkercad |
| **Slicers** | слайсеры: Cura, PrusaSlicer, OrcaSlicer, BambuStudio, Slic3r, KISSlicer |
| **Firmware** | прошивки принтеров: Marlin, Klipper, RepRap Firmware, Smoothieware |
| **Control Software** | управление печатью: OctoPrint, Repetier, SimplyPrint |
| **File Formats** | 3MF, STL, STEP, OBJ, PLY, AMF, DXF, IGES |
| **Model Repositories** | модели: Thingiverse, Printables, MakerWorld, MyMiniFactory, Cults3D, GrabCAD |
| **Online Tools** | браузерные: конвертеры/ремонт STL (Polyvia3D), gcode-вьюверы, QRCode2STL |
| **Filament Materials** | филаменты/поставщики: Hatchbox, eSUN, SUNLU, Protopasta |
| **On-Demand Services** | печать на заказ: Shapeways, Sculpteo, Beamler |

## 🔑 Если только начинаешь — открытый бесплатный стек

- **Моделирование:** [FreeCAD](https://www.freecad.org/) (параметрический CAD), **OpenSCAD** (модель кодом), **Blender** (художественные/органические формы), **Tinkercad** (браузер, для новичков).
- **Слайсинг:** **OrcaSlicer** (популярный форк PrusaSlicer/BambuStudio), **PrusaSlicer**, **Cura** — все бесплатные и кроссплатформенные.
- **Прошивка/управление:** **Marlin** или **Klipper** (прошивка), **OctoPrint** (веб-управление принтером, удобно держать на Raspberry Pi/мини-ПК).
- **Готовые модели:** **Printables** и **Thingiverse** — бесплатные библиотеки STL.
- **Ремонт STL:** браузерный **Polyvia3D** или мешредакторы.

> [!tip] Под Linux владельца
> Базовый стек ставится на Gentoo/Debian/Arch штатно: **FreeCAD / Blender / OpenSCAD / Cura / PrusaSlicer / OrcaSlicer** есть в репозиториях дистрибутивов либо во **Flatpak** (Flathub) / **AppImage**. Слайсеры удобнее всего брать как Flatpak/AppImage (свежее версии). На роутере/Entware смысла нет — это десктоп-софт.

## 🧩 Похожие подборки

- [awesome-drones](../Drones/awesome-drones%20%E2%80%94%20%D0%BF%D0%BE%D0%B4%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20%D1%80%D0%B5%D1%81%D1%83%D1%80%D1%81%D0%BE%D0%B2%20%D0%BF%D0%BE%20%D0%B4%D1%80%D0%BE%D0%BD%D0%B0%D0%BC.md) — тот же формат awesome-списка (а детали для дронов часто **печатают на 3D-принтере** — списки пересекаются по железу).
- У того же автора есть **awesome-fabrication** (более широкий список софта для производства) — если нужен ЧПУ/лазер/общий fabrication.

## 🔗 Ссылки

- Репозиторий: [github.com/ad-si/awesome-3d-printing](https://github.com/ad-si/awesome-3d-printing)
- Источник новости: [@open_source_friend](https://t.me/open_source_friend/5673)
- [Open Maker — параметрические модели по описанию, проверка геометрии и экспорт STL, 3MF и STEP](Open%20Maker%20%E2%80%94%20%D0%BF%D0%B0%D1%80%D0%B0%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5%203D-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D0%B8%20%D1%81%20%D0%98%D0%98%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BA%D0%B0%20%D0%BA%20%D0%BF%D0%B5%D1%87%D0%B0%D1%82%D0%B8.md)
- Связанные: [awesome-drones (подборка по дронам)](../Drones/awesome-drones%20%E2%80%94%20%D0%BF%D0%BE%D0%B4%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20%D1%80%D0%B5%D1%81%D1%83%D1%80%D1%81%D0%BE%D0%B2%20%D0%BF%D0%BE%20%D0%B4%D1%80%D0%BE%D0%BD%D0%B0%D0%BC.md) · [ESP32 (обзор и выбор)](../Electronics/ESP32%20%E2%80%94%20%D0%BE%D0%B1%D0%B7%D0%BE%D1%80%20%D0%B8%20%D0%B2%D1%8B%D0%B1%D0%BE%D1%80%20%D0%B2%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82%D0%B0%20%282026%29.md)

#3DPrinting #3DПечать #Awesome #Reference #Catalog

# مكتبة mahotas للغة APL

مكتبة mahotas للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mahotas`.

## التثبيت

```
عمار مكتبة تحميل mahotas
```

أو من داخل مشروعك:

```apl
استورد mahotas
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mahotas`، فلازم تكون متسطبة:

```
pip install mahotas
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 87، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماهوتاس_بوليجون_سطر` | `mahotas.polygon.line` | دالة |
| `ماهوتاس_بوليجون_فيل_بوليجون` | `mahotas.polygon.fill_polygon` | دالة |
| `ماهوتاس_بوليجون_فيل_كونفيكسهول` | `mahotas.polygon.fill_convexhull` | دالة |
| `ماهوتاس_بوليجون_كونفيكسهول` | `mahotas.polygon.convexhull` | دالة |
| `ماهوتاس_ثريشولدينج_بيرنسين` | `mahotas.thresholding.bernsen` | دالة |
| `ماهوتاس_ثريشولدينج_جبيرنسين` | `mahotas.thresholding.gbernsen` | دالة |
| `ماهوتاس_ثريشولدينج_رك` | `mahotas.thresholding.rc` | دالة |
| `ماهوتاس_ثريشولدينج_سوفت_ثريشولد` | `mahotas.thresholding.soft_threshold` | دالة |
| `ماهوتاس_ثريشولدينج_وتسو` | `mahotas.thresholding.otsu` | دالة |
| `ماهوتاس_ديموس_حمّل` | `mahotas.demos.load` | دالة |
| `ماهوتاس_ديموس_نوكلير_يماج` | `mahotas.demos.nuclear_image` | دالة |
| `ماهوتاس_ديموس_يماج_مسار` | `mahotas.demos.image_path` | دالة |
| `ماهوتاس_ريسيز_ريسيز_إلى` | `mahotas.resize.resize_to` | دالة |
| `ماهوتاس_ريسيز_ريسيز_رجب_إلى` | `mahotas.resize.resize_rgb_to` | دالة |
| `ماهوتاس_ريسيز_يمريسيز` | `mahotas.resize.imresize` | دالة |
| `ماهوتاس_سيتاتيون` | `mahotas.citation` | دالة |
| `ماهوتاس_سيجمينتاتيون_جفورونوي` | `mahotas.segmentation.gvoronoi` | دالة |
| `ماهوتاس_سيجمينتاتيون_سليك` | `mahotas.segmentation.slic` | دالة |
| `ماهوتاس_فيتوريس_تيكستور_كوكورينك` | `mahotas.features.texture.cooccurence` | دالة |
| `ماهوتاس_فيتوريس_تيكستور_هاراليك` | `mahotas.features.texture.haralick` | دالة |
| `ماهوتاس_فيتوريس_تيكستور_هاراليك_فيتوريس` | `mahotas.features.texture.haralick_features` | دالة |
| `ماهوتاس_فيتوريس_سورف_ديسكريبتورس` | `mahotas.features.surf.descriptors` | دالة |
| `ماهوتاس_فيتوريس_سورف_دينس` | `mahotas.features.surf.dense` | دالة |
| `ماهوتاس_فيتوريس_سورف_سورف` | `mahotas.features.surf.surf` | دالة |
| `ماهوتاس_فيتوريس_سورف_شو_سورف` | `mahotas.features.surf.show_surf` | دالة |
| `ماهوتاس_فيتوريس_سورف_ينتيجرال` | `mahotas.features.surf.integral` | دالة |
| `ماهوتاس_فيتوريس_سورف_ينتيريست_بوينتس` | `mahotas.features.surf.interest_points` | دالة |
| `ماهوتاس_فيتوريس_شاب_راوندنيس` | `mahotas.features.shape.roundness` | دالة |
| `ماهوتاس_فيتوريس_شاب_يكسينتريسيتي` | `mahotas.features.shape.eccentricity` | دالة |
| `ماهوتاس_فيتوريس_شاب_يليبس_اكسيس` | `mahotas.features.shape.ellipse_axes` | دالة |
| `ماهوتاس_فيتوريس_كلي_اقرأ_بو` | `mahotas.features_cli.read_bw` | دالة |
| `ماهوتاس_فيتوريس_كلي_برينت_خطأ` | `mahotas.features_cli.print_error` | دالة |
| `ماهوتاس_فيتوريس_كلي_مين` | `mahotas.features_cli.main` | دالة |
| `ماهوتاس_فيتوريس_مومينتس_مومينتس` | `mahotas.features.moments.moments` | دالة |
| `ماهوتاس_كولورس_رجب_2_جري` | `mahotas.colors.rgb2grey` | دالة |
| `ماهوتاس_كولورس_رجب_2_سيبيا` | `mahotas.colors.rgb2sepia` | دالة |
| `ماهوتاس_كولورس_رجب_2_كسيز` | `mahotas.colors.rgb2xyz` | دالة |
| `ماهوتاس_كولورس_رجب_2_لاب` | `mahotas.colors.rgb2lab` | دالة |
| `ماهوتاس_كولورس_كسيز_2_رجب` | `mahotas.colors.xyz2rgb` | دالة |
| `ماهوتاس_كولورس_كسيز_2_لاب` | `mahotas.colors.xyz2lab` | دالة |
| `ماهوتاس_لابيليد_احذف_بورديرينج` | `mahotas.labeled.remove_bordering` | دالة |
| `ماهوتاس_لابيليد_احذف_ريجيونس` | `mahotas.labeled.remove_regions` | دالة |
| `ماهوتاس_لابيليد_احذف_ريجيونس_وهير` | `mahotas.labeled.remove_regions_where` | دالة |
| `ماهوتاس_لابيليد_بوبيريم` | `mahotas.labeled.bwperim` | دالة |
| `ماهوتاس_لابيليد_بوردير` | `mahotas.labeled.border` | دالة |
| `ماهوتاس_لابيليد_بورديرس` | `mahotas.labeled.borders` | دالة |
| `ماهوتاس_لابيليد_بوكس` | `mahotas.labeled.bbox` | دالة |
| `ماهوتاس_لابيليد_بيريميتير` | `mahotas.labeled.perimeter` | دالة |
| `ماهوتاس_لابيليد_ريلابيل` | `mahotas.labeled.relabel` | دالة |
| `ماهوتاس_لابيليد_صفّي_لابيليد` | `mahotas.labeled.filter_labeled` | دالة |
| `ماهوتاس_لابيليد_لابيل` | `mahotas.labeled.label` | دالة |
| `ماهوتاس_لابيليد_لابيليد_أدنى` | `mahotas.labeled.labeled_min` | دالة |
| `ماهوتاس_لابيليد_لابيليد_أقصى` | `mahotas.labeled.labeled_max` | دالة |
| `ماهوتاس_لابيليد_لابيليد_حجم` | `mahotas.labeled.labeled_size` | دالة |
| `ماهوتاس_لابيليد_لابيليد_مجموع` | `mahotas.labeled.labeled_sum` | دالة |
| `ماهوتاس_لابيليد_هل_سام_لابيلينج` | `mahotas.labeled.is_same_labeling` | دالة |
| `ماهوتاس_مورف_أغلق` | `mahotas.morph.close` | دالة |
| `ماهوتاس_مورف_أغلق_هوليس` | `mahotas.morph.close_holes` | دالة |
| `ماهوتاس_مورف_افتح` | `mahotas.morph.open` | دالة |
| `ماهوتاس_مورف_توفات_أغلق` | `mahotas.morph.tophat_close` | دالة |
| `ماهوتاس_مورف_توفات_افتح` | `mahotas.morph.tophat_open` | دالة |
| `ماهوتاس_مورف_جلب_ستروكتورينج_يليم` | `mahotas.morph.get_structuring_elem` | دالة |
| `ماهوتاس_مورف_ديسك` | `mahotas.morph.disk` | دالة |
| `ماهوتاس_مورف_ديلات` | `mahotas.morph.dilate` | دالة |
| `ماهوتاس_مورف_ريجماكس` | `mahotas.morph.regmax` | دالة |
| `ماهوتاس_مورف_ريجمين` | `mahotas.morph.regmin` | دالة |
| `ماهوتاس_مورف_سوبم` | `mahotas.morph.subm` | دالة |
| `ماهوتاس_مورف_سيركل_سي` | `mahotas.morph.circle_se` | دالة |
| `ماهوتاس_مورف_سيرود` | `mahotas.morph.cerode` | دالة |
| `ماهوتاس_مورف_كديلات` | `mahotas.morph.cdilate` | دالة |
| `ماهوتاس_مورف_كواتيرشيد` | `mahotas.morph.cwatershed` | دالة |
| `ماهوتاس_مورف_لوكماكس` | `mahotas.morph.locmax` | دالة |
| `ماهوتاس_مورف_لوكمين` | `mahotas.morph.locmin` | دالة |
| `ماهوتاس_مورف_ماجوريتي_صفّي` | `mahotas.morph.majority_filter` | دالة |
| `ماهوتاس_مورف_هيتميس` | `mahotas.morph.hitmiss` | دالة |
| `ماهوتاس_مورف_يرود` | `mahotas.morph.erode` | دالة |
| `ماهوتاس_هيستوجرام_فولهيستوجرام` | `mahotas.histogram.fullhistogram` | دالة |
| `ماهوتاس_يدج_دوج` | `mahotas.edge.dog` | دالة |
| `ماهوتاس_يدج_سوبيل` | `mahotas.edge.sobel` | دالة |
| `ماهوتاس_ينتيربولات_زوم` | `mahotas.interpolate.zoom` | دالة |
| `ماهوتاس_ينتيربولات_سبلين_صفّي` | `mahotas.interpolate.spline_filter` | دالة |
| `ماهوتاس_ينتيربولات_سبلين_صفّي_1_د` | `mahotas.interpolate.spline_filter1d` | دالة |
| `ماهوتاس_ينتيربولات_شيفت` | `mahotas.interpolate.shift` | دالة |
| `ماهوتاس_يو_بيل_يمريد` | `mahotas.io.pil.imread` | دالة |
| `ماهوتاس_يو_بيل_يمساف` | `mahotas.io.pil.imsave` | دالة |
| `ماهوتاس_يو_خطأ_يمريد` | `mahotas.io.error_imread` | دالة |
| `ماهوتاس_يو_خطأ_يمساف` | `mahotas.io.error_imsave` | دالة |
| `ماهوتاس_ديموس_مورفولوجي_T` | `mahotas.demos.morphology.T` | ثابت |
| `ماهوتاس_فيتوريس_كلي_END` | `mahotas.features_cli.END` | ثابت |
| `ماهوتاس_فيتوريس_كلي_GREEN` | `mahotas.features_cli.GREEN` | ثابت |
| `ماهوتاس_فيتوريس_كلي_LIGHT_بوربل` | `mahotas.features_cli.LIGHT_PURPLE` | ثابت |
| `ماهوتاس_فيتوريس_كلي_RED` | `mahotas.features_cli.RED` | ثابت |
| `ماهوتاس_فيتوريس_كلي_بوربل` | `mahotas.features_cli.PURPLE` | ثابت |
| `ماهوتاس_فيتوريس_كلي_يلو` | `mahotas.features_cli.YELLOW` | ثابت |

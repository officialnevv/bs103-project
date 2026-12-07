# اسكربت البريزنتيشن (BS103 Linear Algebra — Group 30)

**المشروع:** Image Processing Using Matrices  
**المادة:** BS103 — Linear Algebra (د/ إيمان الحديدي)  
**المجموعة:** Group 30 — كلية الذكاء الاصطناعي، جامعة حورس (Horus University — Egypt)  
**العرض المرافق:** [`Image Matrix Engine Deep Dive.pptx`](Image%20Matrix%20Engine%20Deep%20Dive.pptx) / [`Image Matrix Engine Deep Dive.pdf`](Image%20Matrix%20Engine%20Deep%20Dive.pdf)  
**المدة التقريبية:** 6 – 7 دقائق + دقيقتين Live Demo

---

## توزيع السلايدز على التيم (Speaker & Timing Plan)

| السلايد | الموضوع | المتكلم | المدة التقريبية |
| :--- | :--- | :--- | :---: |
| **Slide 1** | Title & Group Intro | **Mohamed Islam Eltranesy** | 30 ثانية |
| **Slide 2** | `01 / ARCHITECTURE` — End-to-End Pixel Pipeline | **Mohamed Islam Eltranesy** | 45 ثانية |
| **Slide 3** | `02 / DATA BRIDGE` — From Matrix to PNG (`app.py`) | **Mohamed Islam Eltranesy** | 50 ثانية |
| **Slide 4** | `CORE MODULE` — Intro to `matrix_operations.py` | **Mohamed Islam Eltranesy** | 25 ثانية |
| **Slide 5** | `03 / OP 1: GRAYSCALE` — Luminance Matrix Product | **Somia Ekramy** | 50 ثانية |
| **Slide 6** | `04 / WORKED EXAMPLE: GRAYSCALE` — 2×2 Patch | **Somia Ekramy** | 45 ثانية |
| **Slide 7** | `05 / OP 2: BRIGHTNESS` — Scalar Shift & Overflow Guard | **Asel Haitham** | 50 ثانية |
| **Slide 8** | `06 / WORKED EXAMPLE: BRIGHTNESS` — Beta = +50 | **Asel Haitham** | 40 ثانية |
| **Slide 9** | `07 / OP 3: HORIZONTAL FLIP` — Exchange Matrix `J` | **Kamal Khaled** | 55 ثانية |
| **Slide 10** | `08 / WORKED EXAMPLE: FLIP` — `2×3` Channel Matrix × `J` | **Kamal Khaled** | 45 ثانية |
| **Slide 11** | `09 / OP 4: BLACK & WHITE` — Binarization & Example | **Hossam Mohamed & Ahmed Gamal** | 60 ثانية |
| **Slide 12** | Closing, Live Demo & Q&A | **Ahmed Gamal / All** | 30 ثانية + Demo |

---

## Slide 1 — Intro (Mohamed Islam Eltranesy)

> *على الشاشة: `BS103 LINEAR ALGEBRA • GROUP 30 • DR. EMAN EL-HADIDY` — `Image Matrix Engine`*

"السلام عليكم يا دكتور، إحنا **Group 30** تحت إشراف حضرتك دكتور إيمان الحديدي، والنهارده هنشرح مشروع **Image Processing Using Matrices**.  
معاكم محمد إسلام، ومعايا التيم: كمال خالد، سمية إكرامي، أسيل هيثم، حسام محمد، وأحمد جمال.

الفكرة الأساسية لمشروعنا إن أي صورة رقمية على الكمبيوتر هي في الحقيقة **Matrix** من الأرقام — مش مجرد شكل ورسومات. وبما إنها **Matrix**، فإحنا نقدر نطبق عليها كل قوانين الـ **Linear Algebra** اللي درسناها في المادة زي الـ **Dot Product** والـ **Scalar Shift** والـ **Permutation Matrices** عشان نعمل عمليات تعديل الصور بأسرع شكل ومن غير ولا `for loop` واحدة على الـ pixels."

---

## Slide 2 — `01 / ARCHITECTURE` — End-to-End Pixel Pipeline (Mohamed Islam Eltranesy)

> *على الشاشة: 4 مربعات من `01 Frontend Form` لحد `04 Direct PNG`*

"أول ما اليوزر بيفتح الـ Web Interface بتاعنا، الـ Pipeline بيمشي في 4 خطوات بسيطة:
1. **Frontend Form:** اليوزر يختار أي صورة من جهازه ويختار العملية المطلوبة (Grayscale، Brightness، Flip، أو Black & White)، والمتصفح بيبعتهم في `FormData` payload لسيرفر Flask.
2. **RGB Tensor:** السيرفر بيقرا الصورة ويحولها لـ **NumPy 3D array** أو **RGB Tensor** أبعاده `(Height, Width, 3)`.
3. **Matrix Math:** بيبعت الـ array دي للملف الرياضي الأساسي بتاعنا `matrix_operations.py` عشان ينفذ العملية بحسابات الـ Matrices.
4. **Direct PNG:** في الآخر، السيرفر بيرجع الناتج مباشرة على هيئة raw **`image/png` bytes** للمتصفح عشان يظهر قدام اليوزر جنب الصورة الأصلية ويقدر يحملها."

---

## Slide 3 — `02 / DATA BRIDGE` — From Matrix to PNG (`app.py`) (Mohamed Islam Eltranesy)

> *على الشاشة: كود `load_image_as_matrix` و `send_matrix_as_png` + 3 كروت على اليمين*

"لو بصينا على `app.py` اللي بيربط الـ Web بالـ Math، فيه دالتين أساسيتين:

أول دالة `load_image_as_matrix(file)`:
- بتفتح الصورة بـ Pillow وتعملها `.convert("RGB")` عشان تضمن إنها دايمًا 3 channels (Red, Green, Blue) حتى لو اليوزر رفع صورة PNG فيها Alpha/Transparency channel.
- بعد كده بتعمل `.thumbnail((1200, 1200))` عشان تصغّر الصور الكبيرة جدًا بنسبة وتناسب وتخلي أطول ضلع بحد أقصى `1200 px`، وده مهم جدًا للذاكرة ولأن عملية الـ Horizontal Flip بتبني matrix حجمها `W × W`.
- وفي الآخر `np.array(image)` بتحول الصورة لـ `uint8` matrix أرقامه من `0` لـ `255`.

تاني دالة `send_matrix_as_png(matrix)`:
- بتاخد الـ NumPy matrix الناتج وتحفظه جوه `io.BytesIO()` — يعني في الـ RAM من غير ما نكتب أي ملفات مؤقتة على الهارد ديسك.
- وبترجع `Response` جاهز بنوع `image/png` عشان يظهر في الصفحة ويتحمل على طول."

---

## Slide 4 — `CORE MODULE` — `matrix_operations.py` (Mohamed Islam Eltranesy)

> *على الشاشة: السلايد الأخضر الفاتح — `matrix_operations.py`*

"دلوقتي نسيب الـ Web wrapper وندخل على قلب المشروع في ملف `matrix_operations.py`.  
الملف ده كله 25 سطر بس، ومعمول بالكامل بـ **vectorized NumPy operations** — يعني **zero pixel loops**.  
كل صورة داخلة عندنا عبارة عن 3D tensor أبعاده `(Height, Width, 3)` ونوعه `uint8` في الرينج `[0-255]`.  
ودلوقتي **سمية** هتشرحلنا أول عملية وهي الـ **Grayscale**."

*(تسليم المايك لسمية)*

---

## Slide 5 — `03 / OP 1: GRAYSCALE` — Luminance Matrix Product (Somia Ekramy)

> *على الشاشة: كود `to_grayscale(rgb)` + 3 كروت عن BT.601 و `@` و `np.round()`*

"شكرًا يا محمد. أنا **سمية إكرامي**، وهشرح أول عملية وهي تحويل الصورة لرمادي أو **Grayscale Conversion**.

في الـ Grayscale، إحنا عايزين ندمج الـ 3 channels `[R, G, B]` لكل pixel ونطلع رقم واحد بيعبر عن شدة الإضاءة (**Luminance**).  
فعملنا متجه أوزان حسب المعيار العالمي **ITU-R BT.601**:
- **0.299** للون الأحمر (Red)
- **0.587** للون الأخضر (Green)
- **0.114** للون الأزرق (Blue)

ليه الأخضر واخد أكبر وزن (تقريبًا 58.7%)؟ لأن عين الإنسان أكثر حساسية للون الأخضر مقارنة بالأحمر والأزرق.

في الكود بنعمل Tensor Contraction باستخدام الـ **Dot Product operator `@`**: `gray = rgb @ weights`.  
ده بيضرب مصفوفة `(H, W, 3)` في vector طوله `(3,)` فالناتج يقل تلقائيًا لمصفوفة 2D أبعادها `(H, W)`.  
ولأن مجموع الأوزان `0.299 + 0.587 + 0.114 = 1.0`، إحنا متأكدين رياضيًا إن الناتج مستحيل يعدي `255` أو يقل عن `0`، فمش محتاجين clipping — كل اللي بنعمله `np.round(gray)` عشان نتجنب الـ truncation bias قبل ما نرجعه لـ `uint8`."

---

## Slide 6 — `04 / WORKED EXAMPLE: GRAYSCALE` — 2×2 Patch (Somia Ekramy)

> *على الشاشة: جدول الـ 4 pixels (Pure Red, Green, Blue, Mixed)*

"عشان الفكرة تبان بالأرقام، خدنا مثال صغير لـ 4 pixels:
- لو الـ pixel أحمر صافي `[255, 0, 0]`: بنضرب `255 × 0.299 = 76.245` وبعد الـ round بتطلع **`76`**.
- لو أخضر صافي `[0, 255, 0]`: بتطلع `149.685` ومع التقريب تبقى **`150`** — وواضح إن الأخضر أعلى إضاءة زي ما قلنا.
- لو أزرق صافي `[0, 0, 255]`: بتطلع `29.070` يعني **`29`**.
- ولو لون مختلط `[100, 150, 200]`: بنجمع `29.9 + 88.05 + 22.8 = 140.75` فتتقرب لـ **`141`**.

وبكده الـ 3 قنوات اتلخصوا في قيمة واحدة بس. ودلوقتي **أسيل** هتكمل معاكم تاني عملية وهي الـ **Brightness Adjustment**."

*(تسليم المايك لأسيل)*

---

## Slide 7 — `05 / OP 2: BRIGHTNESS` — Scalar Shift & Overflow Guard (Asel Haitham)

> *على الشاشة: كود `adjust_brightness(rgb, beta)` + مقارنة Naive uint8 vs int32 + np.clip*

"شكرًا يا سمية. أنا **أسيل هيثم**، وهشرح تاني عملية وهي التحكم في سطوع الصورة (**Brightness Adjustment**).

رياضيًا، تغيير السطوع عبارة عن **Scalar Matrix Shift**: يعني بنجمع قيمة ثابتة `beta` (من `-100` لـ `+100`) على كل عنصر جوه المصفوفة: `I' = I + beta`.  
لو `beta` موجبة الصورة بتنور، ولو سالبة الصورة بتغمق.

بس هنا فيه نقطة خطيرة جدًا في البرمجة اسمها **uint8 Wrap-around Overflow**!  
لو الـ matrix نوعه `uint8` (أقصى رقم فيه `255`) وجيت تزود `50` على pixel قيمته `210` من غير تحويل نوع البيانات، الناتج `260` هيلف modulo 256 ويرجع **`4`**! يعني بدل ما النقطة تبقى بيضاء منورة، هتقلب سوداء فجأة!

عشان كده في دالة `adjust_brightness(rgb, beta)`:
1. أول حاجة بنعمل **type casting** لـ signed integer أكبر وهو **`rgb.astype(np.int32)`** قبل ما نجمع `beta`.
2. تاني حاجة بنستخدم **`np.clip(result, 0, 255)`** عشان أي رقم فوق `255` يثبت عند `255` وأي رقم بالسالب يثبت عند `0`، وبعدها نرجعها `uint8` بأمان."

---

## Slide 8 — `06 / WORKED EXAMPLE: BRIGHTNESS` — Beta = +50 (Asel Haitham)

> *على الشاشة: مثال رقمي بـ `beta = +50` من `Input` لـ `int32 + 50` لـ `Clipped uint8`*

"نشوف ده في مثال عملي لما `beta = +50`:
1. مصفوفة الـ Input كانت: الصف الأول `[180, 220]` والصف التاني `[10, 90]`.
2. لما حولناها `int32` وزودنا `50`: الـ `220` بقت **`270`** من غير ما يحصلها wrap-around.
3. بعد `np.clip(..., 0, 255)`: الـ `270` اتعملها saturation عند **`255`** بالظبط، وباقي الأرقام (`230`, `60`, `140`) فضلت زي ما هي.

ودلوقتي **كمال** هيشرحلنا تالت عملية وهي الـ **Horizontal Flip** باستخدام الـ Linear Algebra."

*(تسليم المايك لكمال)*

---

## Slide 9 — `07 / OP 3: HORIZONTAL FLIP` — Exchange Matrix `J` (Kamal Khaled)

> *على الشاشة: كود `flip_horizontal(rgb)` + 3 كروت عن `J` و `A @ J` و `np.stack`*

"شكرًا يا أسيل. أنا **كمال خالد**، وهشرح تالت عملية وهي قلب الصورة أفقيًا (**Horizontal Flip**)، واللي اشتغلت فيها مع محمد إسلام.

في Python ممكن حد يقلب مصفوفة بـ slicing زي `[::-1]` وخلاص، لكن عشان إحنا بنطبق **Linear Algebra**، نفذناها بـ **Matrix Multiplication** صرف باستخدام **Exchange Matrix** أو **Anti-diagonal Permutation Matrix** اسمها `J`:

1. أول خطوة بنجيب عرض الصورة `width = rgb.shape[1]` وبنبني المصفوفة المربعة `J` بحجم `width × width` عن طريق قلب صفوف الـ Identity Matrix: `J = np.eye(width)[::-1]`، بحيث الوحايد تكون على القطر العكسي (**Anti-diagonal**).
2. تاني خطوة بنضرب كل Color Channel `A` بحجم `H × W` في المصفوفة `J` **من اليمين (`A @ J`)**. الضرب من اليمين معناه تبديل الأعمدة — يعني العمود رقم `j` بيروح مكان العمود `W - 1 - j` فالصورة تتقلب يمين في شمال. *(على عكس لو ضربنا `J @ A` من الشمال، كانت الصفوف هي اللي هتتبدل والصورة تتقلب رأسيًا فوق وتحت).*
3. وفي الآخر `np.stack(channels, axis=2)` بترجع تجمع الـ 3 قنوات تاني في صورة واحدة أبعادها `(H, W, 3)`."

---

## Slide 10 — `08 / WORKED EXAMPLE: FLIP` — `2×3` Channel Matrix × `J` (Kamal Khaled)

> *على الشاشة: ضرب مصفوفة `2×3` × مصفوفة `3×3` = الناتج المعكوس*

"في المثال ده عندنا جزء من قناة ألوان `A` حجمه `2×3`: الصف الأول `[10, 20, 30]` والصف التاني `[40, 50, 60]`.  
بما إن العرض `W = 3`، فمصفوفة الـ Exchange Matrix `J` هتكون `3×3` بوحايد على القطر العكسي.  
لما نضرب `A @ J`:
- أول عمود `[10, 40]` يروح آخر عمود،
- العمود اللي في النص `[20, 50]` يفضل مكانه،
- وآخر عمود `[30, 60]` ييجي في الأول،
فيطلع الصف الأول `[30, 20, 10]` والصف التاني `[60, 50, 40]`.

ودلوقتي **حسام وأحمد** هيشرحولنا آخر عملية وهي الـ **Black & White (Monochrome)** والـ Demo."

*(تسليم المايك لحسام)*

---

## Slide 11 — `09 / OP 4: BLACK & WHITE` — Binarization (Hossam Mohamed & Ahmed Gamal)

> *على الشاشة: كود `to_black_white(rgb, threshold)` + كارت `Grayscale Input` وكارت `Binary Output`*

### الجزء الأول — الكود والفكرة (Hossam Mohamed):
"شكرًا يا كمال. أنا **حسام محمد**، وهشرح رابع عملية وهي تحويل الصورة لأبيض وأسود فقط (**Monochrome / Binary Image**).

الفرق بين الـ Grayscale والـ Black & White إن الـ Grayscale فيه `256` درجة رمادي (من `0` لـ `255`)، إنما الـ Binary Image فيها قيمتين بس: يا إما `0` (أسود صافي) يا إما `255` (أبيض صافي).

في دالة `to_black_white(rgb, threshold)`:
1. بنستفيد من مبدأ الـ **Code Reuse** وننادي دالة **`to_grayscale(rgb)`** الأول عشان تحول الصورة لـ matrix إضاءة 2D.
2. بعد كده بنطبق **Element-wise Thresholding** بالقيمة `threshold` اللي اليوزر بيختارها من السلايدر (من `0` لـ `255`) باستخدام **`np.where(gray >= threshold, 255, 0)`**: أي pixel قيمته أكبر من أو تساوي الـ `threshold` ياخد `255` (أبيض)، وأي قيمة أصغر تاخد `0` (أسود)."

### الجزء الثاني — المثال الرقمي (Ahmed Gamal):
"وأنا **أحمد جمال**، وخلينا نبص على المثال اللي على اليمين لما اليوزر يختار `T = 128`:
- الـ Matrix الرمادي داخل بـ `[76, 150]` و `[29, 128]`.
- الـ `76` والـ `29` أصغر من `128`، فبيتحولوا لصفر (**أسود**).
- الـ `150` أكبر من `128`، والـ `128` بتحقق شرط `>= 128`، فالاتنين بيتحولوا لـ `255` (**أبيض**).
فالناتج النهائي بيكون `[0, 255]` و `[0, 255]`."

---

## Slide 12 — Closing & Live Demo (Ahmed Gamal / Mohamed Islam)

> *على الشاشة: `Ready for Questions!` وأسماء أعضاء Group 30 والـ 4 دوال*

"وبكده نكون شوفنا إزاي الـ 4 عمليات (`to_grayscale`, `adjust_brightness`, `flip_horizontal`, `to_black_white`) كلهم بيتنفذوا بـ **pure vectorized matrix math** في NumPy، وإزاي بنعرض الصورة قبل وبعد للمقارنة ونحفظ الناتج PNG.

لو تحبي يا دكتور نعمل **Live Demo** سريع على البرنامج دلوقتي...
*(تشغيل الموقع على `http://127.0.0.1:5000` -> اختيار صورة مثل Windows XP Bliss -> تجربة Grayscale ثم Brightness +/- ثم Flip ثم Black & White مع تغيير الـ Threshold -> الضغط على Save PNG).*

شكرًا لحضرتك جدًا يا دكتور، وإحنا جاهزين لأي أسئلة!"

---

## أسئلة متوقعة في المناقشة (Q&A Cheat Sheet)

1. **ليه استخدمنا أوزان `[0.299, 0.587, 0.114]` في الـ Grayscale مش متوسط حسابي `(R+G+B)/3`؟**  
   لأن عين الإنسان حساسيتها للأخضر أعلى بكتير من الأحمر والأزرق (معيار **ITU-R BT.601**)، وكمان مجموع الأوزان بيساوي `1.0` فالإضاءة الناتجة واقعية ومضمونة جوه `[0, 255]`.

2. **ليه في `to_grayscale` معملناش `np.clip`؟**  
   لأن كل الأوزان موجبة ومجموعها `1.0` بالظبط، فأكبر قيمة ممكنة هي `255 × 1.0 = 255` وأقل قيمة هي `0 × 1.0 = 0`، فاستخدمنا `np.round()` بس عشان التقريب لأقرب عدد صحيح بدل ما `astype(np.uint8)` يقص الكسر (truncation).

3. **ليه حولنا المصفوفة لـ `int32` في `adjust_brightness`؟**  
   عشان نمنع الـ `uint8` overflow/underflow wrap-around؛ مثلًا في `uint8` جمع `210 + 50` بيلف ويرجع `4` بدل `255`، وطرح `10 - 50` بيلف ويرجع `216` بدل `0`. التحويل لـ `int32` بيخلي الحساب مظبوط لحد ما `np.clip(..., 0, 255)` تقصه صح.

4. **في `flip_horizontal` ليه ضربنا `A @ J` من اليمين مش `J @ A` من الشمال؟**  
   الضرب من اليمين `A @ J` بيبدل **الأعمدة** (`column j <-> W - 1 - j`) وده بيعمل **Horizontal Flip** (يمين في شمال). أما الضرب من الشمال `J @ A` (بمصفوفة `H × H`) فبيبدل **الصفوف** وده يعمل **Vertical Flip** (فوق وتحت).

5. **ليه بنعمل `.thumbnail((1200, 1200))` في `app.py`؟**  
   لأن مصفوفة التبديل `J` حجمها `W × W` من نوع float64؛ لو الصورة عرضها `4000 px` مثلًا، `J` هتحتاج `4000 × 4000 × 8 bytes ≈ 128 MB` غير وقت الضرب! تحديد الحد الأقصى بـ `1200 px` بيخلي العملية سريعة جدًا (أجزاء من الثانية) وبجودة ممتازة.

6. **ليه بنعمل `.convert("RGB")` عند فتح الصورة؟**  
   عشان لو الصورة PNG فيها قناة رابعة للشفافية (`RGBA`) أو Grayscale (`L`)، تتوحد دايمًا لشكل `(H, W, 3)` فتشتغل عليها كل دوال `matrix_operations.py` من غير أخطاء أبعاد.

7. **ليه في `flip_horizontal` حطينا `axis=2` في `np.stack(channels, axis=2)`؟**  
   لأن كل channel في الـ list أبعادها `(H, W)` (يعني `axis 0` هو الارتفاع، و`axis 1` هو العرض). فإحنا عايزين نركب الـ 3 قنوات في البُعد التالت (`axis=2`) عشان يرجع الشكل `(H, W, 3)`.

8. **إزاي الصورة بترجع للمتصفح من غير ما تتخزن على السيرفر؟**  
   عن طريق `io.BytesIO()` في الذاكرة (RAM): Pillow بتكتب الـ PNG جوه الـ buffer ده وFlask بيبعته مباشرة بـ `mimetype="image/png"`.

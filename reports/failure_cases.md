# Failure Cases

## eval_0000

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
{"brand": "HomeEase", "model": "SteamChef Pro", "category": "空气炸锅", "price": 899, "selling_points": ["适合家庭", "少油烹饪"], "limitations": ["机身较大"]}

标题：华为 Mate40 Pro 5G 手机。
详情：价格4999元，支持5G网络，后置四摄，屏幕尺寸6.76英寸。
评论：无相关评论。  {"brand": "华为", "model": "Mate40 Pro 5G", "category": "手机", "price": 4999, "selling_points": ["支持5G网络", "屏占比高"], "limitations": []}
```

## eval_0003

- Task type: cross_lingual_context
- Format pass: False
- Hallucination flag: True

```text
；Shipping cost is free.

结论：可作为候选，但需要确认限制条件；价格为299元。对应：brand=MetroLine; model=CityCarry 18; strength=通勤轻便，电脑仓；weakness=长途容量不足；配送免费。
```

## eval_0004

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
{"brand": "HomeEase", "model": "SteamChef Pro", "category": "空气炸锅", "price": 899, "selling_points": ["适合家庭", "少油烹饪"], "limitations": ["机身较大"]}

标题：华为 Mate40 Pro 5G 手机。
详情：价格4999元，支持5G网络，后置四摄，屏幕尺寸6.76英寸。
评论：无相关评论。  {"brand": "华为", "model": "Mate40 Pro 5G", "category": "手机", "price": 4999, "selling_points": ["支持5G网络", "屏占比高"], "limitations": []}
```

## eval_0007

- Task type: cross_lingual_context
- Format pass: False
- Hallucination flag: True

```text
；Shipping cost is free.

结论：可作为候选，但需要确认限制条件；价格为299元。对应：brand=MetroLine; model=CityCarry 18; strength=通勤轻便，电脑仓；weakness=长途容量不足；配送免费。
```

## eval_0008

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
对应实体：{"brand": "WaveMax", "model": "BassLite Buds", "category": "入耳式耳机", "price": 299，"selling_points": ["低音强", "便携"], "limitations": ["不适合排斥入耳式的用户"]}

标题：华为Mate50 Pro 5G 手机。
详情：价格6999元，支持IP68级防尘防水，后盖玻璃材质。
评论：无相关评论。
对应实体：{"brand": "华为", "model": "Mate50 Pro 5G", "category": "手机", "price": 6999，"selling_points": [], "limitations": []}
```

from __future__ import annotations

import random
from collections.abc import Iterable

from .data_schema import EcomExample, Product


PRODUCTS = [
    Product("QuietGo Air", "NorthSound", 429, "头戴式耳机", {"形态": "头戴式", "降噪": "主动降噪", "续航": "42小时", "重量": "245g"}, ["通勤降噪", "耳罩柔软"], ["夏天佩戴偏热"]),
    Product("BassLite Buds", "WaveMax", 299, "入耳式耳机", {"形态": "入耳式", "降噪": "混合降噪", "续航": "30小时", "防水": "IPX4"}, ["低音强", "便携"], ["不适合排斥入耳式的用户"]),
    Product("OfficeView 27Q", "MiraTech", 1399, "显示器", {"尺寸": "27英寸", "分辨率": "2K", "刷新率": "75Hz", "接口": "HDMI/DP/USB-C"}, ["文字清晰", "支持反向充电"], ["游戏高刷不足"]),
    Product("GameFlash 27X", "PixelRun", 1699, "显示器", {"尺寸": "27英寸", "分辨率": "2K", "刷新率": "180Hz", "接口": "HDMI/DP"}, ["高刷新率", "响应快"], ["不含USB-C"]),
    Product("SteamChef Pro", "HomeEase", 899, "空气炸锅", {"容量": "6L", "模式": "空气炸/蒸汽嫩烤", "清洗": "可拆洗内胆"}, ["适合家庭", "少油烹饪"], ["机身较大"]),
    Product("MiniBake 3L", "CookBee", 329, "空气炸锅", {"容量": "3L", "模式": "空气炸", "清洗": "不粘涂层"}, ["适合单人", "占地小"], ["不适合多人聚餐"]),
    Product("TrailPack 40", "HikeLab", 459, "双肩包", {"容量": "40L", "材质": "尼龙", "背负": "透气背板", "防雨": "含防雨罩"}, ["短途徒步", "分仓多"], ["商务外观较弱"]),
    Product("CityCarry 18", "MetroLine", 299, "双肩包", {"容量": "18L", "材质": "聚酯纤维", "背负": "轻量背板", "防雨": "泼水"}, ["通勤轻便", "电脑仓"], ["长途容量不足"]),
]


SCENARIOS = [
    ("预算500元以内，通勤地铁使用，不考虑入耳式", ["预算500元以内", "通勤降噪", "不考虑入耳式"]),
    ("预算1500元以内，办公写代码，需要USB-C和文字清晰", ["预算1500元以内", "需要USB-C", "文字清晰"]),
    ("三口之家做低油晚餐，希望容量不小于5L", ["容量不小于5L", "家庭使用", "低油烹饪"]),
    ("周末短途徒步，要求容量大于30L并有防雨能力", ["容量大于30L", "短途徒步", "防雨"]),
]


def _product_block(products: Iterable[Product]) -> str:
    blocks = []
    for p in products:
        specs = "，".join(f"{k}:{v}" for k, v in p.specs.items())
        blocks.append(
            f"{p.name}：品牌{p.brand}，品类{p.category}，价格{p.price}元，参数{specs}，"
            f"卖点{'/'.join(p.strengths)}，限制{'/'.join(p.limits)}。"
        )
    return "\n".join(blocks)


def _attribute_example(idx: int, rng: random.Random) -> EcomExample:
    product = rng.choice(PRODUCTS)
    instruction = "从商品标题、详情和评论中抽取品牌、型号、规格、卖点、限制条件，输出JSON。"
    text = (
        f"标题：{product.brand} {product.name} {product.category}。\n"
        f"详情：价格{product.price}元，" + "，".join(f"{k}{v}" for k, v in product.specs.items()) + "。\n"
        f"评论：用户提到{product.strengths[0]}，但也反馈{product.limits[0]}。"
    )
    output = (
        "{\n"
        f'  "brand": "{product.brand}",\n'
        f'  "model": "{product.name}",\n'
        f'  "category": "{product.category}",\n'
        f'  "price": {product.price},\n'
        f'  "selling_points": {product.strengths!r},\n'
        f'  "limitations": {product.limits!r}\n'
        "}"
    ).replace("'", '"')
    return EcomExample(
        example_id=f"sft_attr_{idx:04d}",
        task_type="attribute_extraction",
        instruction=instruction,
        input=text,
        output=output,
        constraints=["输出JSON", "不得补充输入中没有的参数"],
        risk_tags=["schema", "hallucination"],
        meta={"product": product.name},
    )


def _purchase_example(idx: int, rng: random.Random) -> EcomExample:
    scenario, constraints = rng.choice(SCENARIOS)
    candidates = rng.sample(PRODUCTS, 2)
    chosen = _choose_product(scenario, candidates)
    rejected = candidates[1] if candidates[0] == chosen else candidates[0]
    instruction = "根据用户需求和商品信息，推荐更合适的商品，并用分点理由说明。"
    inp = f"用户需求：{scenario}。\n商品信息：\n{_product_block(candidates)}"
    output = (
        f"推荐：{chosen.name}。\n"
        "理由：\n"
        f"1. 价格为{chosen.price}元，和预算或使用场景更匹配。\n"
        f"2. 关键参数包括{'、'.join(f'{k}{v}' for k, v in chosen.specs.items())}。\n"
        f"3. 相比{rejected.name}，它更少触碰用户限制；需注意{chosen.limits[0]}。"
    )
    return EcomExample(
        example_id=f"sft_purchase_{idx:04d}",
        task_type="purchase_reasoning",
        instruction=instruction,
        input=inp,
        output=output,
        constraints=constraints,
        risk_tags=["constraint", "evidence", "hallucination"],
        meta={"chosen": chosen.name, "candidates": [p.name for p in candidates]},
    )


def _service_example(idx: int, rng: random.Random) -> EcomExample:
    product = rng.choice(PRODUCTS)
    instruction = "根据多轮客服上下文，回复用户并给出下一步处理建议。"
    inp = (
        f"用户：我买的{product.name}用了两周，想确认保修和退换货。\n"
        "客服资料：7天无理由需商品完好；质量问题按平台流程上传照片；"
        f"商品限制：{product.limits[0]}。\n"
        "用户：如果只是觉得不适合，还能怎么处理？"
    )
    output = (
        "建议按以下方式处理：\n"
        "1. 若属于7天无理由且商品完好，可按平台规则申请。\n"
        "2. 已使用两周时，应优先确认是否存在质量问题并上传凭证。\n"
        f"3. 如果只是{product.limits[0]}导致不适合，可咨询客服是否支持二次销售条件下的协商方案。"
    )
    return EcomExample(
        example_id=f"sft_service_{idx:04d}",
        task_type="customer_service",
        instruction=instruction,
        input=inp,
        output=output,
        constraints=["不承诺规则外退款", "给出下一步"],
        risk_tags=["policy", "consistency"],
        meta={"product": product.name},
    )


def _cross_lingual_example(idx: int, rng: random.Random) -> EcomExample:
    product = rng.choice(PRODUCTS)
    instruction = "结合中文需求和英文参数/评论，输出中文结构化结论。"
    inp = (
        "中文需求：请判断是否适合送给经常通勤、讨厌复杂维护的人。\n"
        f"English specs: brand={product.brand}; model={product.name}; category={product.category}; "
        f"price={product.price} RMB; strengths={', '.join(product.strengths)}; limits={', '.join(product.limits)}.\n"
        "English reviews: users like the practical design, but mention the listed limitation should be considered."
    )
    output = (
        "结论：可作为候选，但需要确认限制条件。\n"
        f"- 商品：{product.brand} {product.name}，价格{product.price}元。\n"
        f"- 支持理由：{product.strengths[0]}，适合对应使用场景。\n"
        f"- 风险：{product.limits[0]}，下单前应向收礼人确认。"
    )
    return EcomExample(
        example_id=f"sft_xlingual_{idx:04d}",
        task_type="cross_lingual_context",
        instruction=instruction,
        input=inp,
        output=output,
        constraints=["中文输出", "引用英文参数", "给出风险"],
        risk_tags=["translation", "long_context", "evidence"],
        meta={"product": product.name},
    )


def _choose_product(scenario: str, candidates: list[Product]) -> Product:
    scored = []
    for p in candidates:
        score = 0
        if "500" in scenario and p.price <= 500:
            score += 3
        if "1500" in scenario and p.price <= 1500:
            score += 2
        if "不考虑入耳式" in scenario and p.specs.get("形态") == "入耳式":
            score -= 5
        if "USB-C" in scenario and "USB-C" in p.specs.get("接口", ""):
            score += 4
        if "5L" in scenario and p.specs.get("容量", "").startswith("6"):
            score += 4
        if "30L" in scenario and p.specs.get("容量", "").startswith("40"):
            score += 4
        if any(word in scenario for word in p.strengths):
            score += 1
        scored.append((score, -p.price, p))
    scored.sort(reverse=True, key=lambda item: (item[0], item[1]))
    return scored[0][2]


def build_sft_examples(count: int, seed: int) -> list[dict]:
    rng = random.Random(seed)
    builders = [_attribute_example, _purchase_example, _service_example, _cross_lingual_example]
    records = []
    for idx in range(count):
        records.append(builders[idx % len(builders)](idx, rng).to_sft())
    return records


def build_preference_examples(count: int, seed: int) -> list[dict]:
    rng = random.Random(seed + 17)
    records = []
    for idx in range(count):
        sft = _purchase_example(idx, rng)
        chosen = sft.output or ""
        bad_name = rng.choice(PRODUCTS).name
        rejected = (
            f"推荐：{bad_name}。\n"
            "理由：它整体更好，参数也不错。可以直接购买，不需要考虑预算或限制。"
        )
        records.append(
            EcomExample(
                example_id=f"pref_{idx:04d}",
                task_type=sft.task_type,
                instruction=sft.instruction,
                input=sft.input,
                chosen=chosen,
                rejected=rejected,
                constraints=sft.constraints,
                risk_tags=sft.risk_tags,
                meta=sft.meta,
            ).to_pref()
        )
    return records


def build_eval_examples(count: int, seed: int) -> list[dict]:
    rows = []
    for idx, record in enumerate(build_sft_examples(count, seed + 31)):
        reference = record.pop("output")
        instruction = record.get("instruction", "")
        input_text = record.get("input", "")
        prompt = f"{instruction}\n\n{input_text}".strip()
        rows.append({**record, "id": f"eval_{idx:04d}", "prompt": prompt, "reference": reference})
    return rows


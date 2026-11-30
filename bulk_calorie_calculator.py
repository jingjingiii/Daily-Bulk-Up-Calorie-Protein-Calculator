def calc_bulk_plan(weight_kg: float, intensity: str, training_days: int) -> dict:
    # 활동 강도별 기본 칼로리 배수 매핑
    intensity_table = {
        "낮음": 32,   # 주 1~2회 또는 활동량이 적은 경우
        "보통": 36,   # 주 3~4회 규칙적인 운동
        "높음": 40,   # 주 5회 이상 또는 고강도 운동 병행
    }
    multiplier = intensity_table.get(intensity, 36)

    if training_days < 0:
        raise ValueError("주간 운동 횟수는 0 이상이어야 합니다.")

    # 주간 운동 횟수에 따른 증량 잉여 칼로리 설정
    extra_kcal = 400 if training_days >= 4 else 250
    target_kcal = round(weight_kg * multiplier + extra_kcal)

    # 체중 1kg당 단백질 1.8g 기준으로 목표량 산출
    target_protein_g = round(weight_kg * 1.8, 1)

    return {
        "target_kcal": target_kcal,
        "target_protein_g": target_protein_g,
        "multiplier": multiplier,
    }


def get_valid_input() -> None:
    try:
        weight = float(input("현재 체중 입력 (kg) : "))
        if weight <= 0:
            print("체중은 0보다 큰 숫자로 입력해 주세요.")
            return

        intensity = input("운동 강도 입력 (낮음 / 보통 / 높음) : ").strip()
        training_days = int(input("주간 운동 횟수 입력 : "))

        result = calc_bulk_plan(weight, intensity, training_days)
        print(
            f"[목표 섭취량: {result['target_kcal']} kcal / "
            f"단백질 약 {result['target_protein_g']}g | 적용 배수: {result['multiplier']}]"
        )
    except ValueError as e:
        print(f"입력 형식을 확인해 주세요. 올바른 숫자를 입력해야 합니다. ({e})")


if __name__ == "__main__":
    get_valid_input()

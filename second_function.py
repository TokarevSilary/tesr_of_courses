def find_samename(courses, mentors, durations):
    courses_list = []
    for course, mentor, duration in zip(courses, mentors, durations):
        course_dict = {"title": course, "mentors": mentor, "duration": duration}
        courses_list.append(course_dict)

    # Создаём список всех имен преподавателей
    all_names_list = []
    for mentor_list in mentors:
        for mentor in mentor_list:
            name = mentor.split()[0]  # Извлекаем только имя (до пробела)
            all_names_list.append(name)

    # Получаем уникальные имена
    unique_names = sorted(set(all_names_list))

    results = []
    # Для каждого курса ищем преподавателей с одинаковыми именами
    for course in courses_list:
        same_name_list = []
        for name in unique_names:
            count_n = 0
            # Подсчитываем количество преподавателей с этим именем на данном курсе
            for mentor in course["mentors"]:
                if mentor.split()[0] == name:  # Сравниваем имя
                    count_n += 1
            # Если имя встречается более одного раза, добавляем преподавателей с этим именем в список
            if count_n > 1:
                for mentor in course["mentors"]:
                    if mentor.split()[0] == name:
                        same_name_list.append(mentor)

        # Если на курсе есть тёзки, выводим их
        if same_name_list:
            results.append(
                f'На курсе {course["title"]} есть тёзки: {", ".join(sorted(same_name_list))}'
            )
    return results

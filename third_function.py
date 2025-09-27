def top_mentor(courses, mentors):
    mentors_names = []
    for m in mentors:
        course_names = []
        for name in m:
            course_names.append(name.split(" ")[0])
        mentors_names.append(course_names)
    pairs = []

    teacher_names = []

    for id1 in range(len(mentors_names)):
        for id2 in range(len(mentors_names)):
            if id1 == id2:
                continue
            intersection_set = set(mentors_names[id1]) & set(mentors_names[id2])

            if len(intersection_set) > 0:
                pair = tuple(sorted((courses[id1], courses[id2])))
                if pair not in pairs:
                    pairs.append(pair)
                    all_names_sorted = sorted(list(intersection_set))
                    teacher_names.append(
                        f"На курсах '{courses[id1]}' и '{courses[id2]}' преподают: {', '.join(all_names_sorted)}"
                    )
    return teacher_names

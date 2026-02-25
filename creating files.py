import os

lesson_number = "4"  #номер урока
lesson_fullname = 'what is algorythm' # название урока
lesson_part = "part_" + "3"  # часть урока
lesson_partname = 'main attitude_2'  # название части урока
maxexer = 10 #количество заданий

folderLessonName = 'lesson_' + lesson_number + '_' + lesson_fullname  # создание имени главной папки урока
folderPartName = lesson_part + '_' + lesson_partname # название папки с уроком
full_task_name = lesson_part + '_' + lesson_partname + '_'



if not os.path.exists(folderLessonName):
    os.mkdir(folderLessonName)

path = os.path.join(folderLessonName, folderPartName)
if not os.path.exists(path):
    os.mkdir(path)

current_dir = os.getcwd()





for i in range(1, maxexer +1):
    file = open(f'{current_dir}\{folderLessonName}\{folderPartName}\{full_task_name + str(i)}.py' , 'a') # до folderLessonName путь папкиуказывается путь
    file.close()
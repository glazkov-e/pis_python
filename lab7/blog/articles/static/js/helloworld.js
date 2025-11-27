var groupmates = [
     {
          "name": "Александр",
          "surname": "Иванов",
          "group": "БВТ1702",
          "marks": [4, 3, 5]
          },
     {
          "name": "Иван",
          "surname": "Петров",
          "group": "БСТ1702",
          "marks": [4, 4, 4]
          },
     {
          "name": "Кирилл",
          "surname": "Смирнов",
          "group": "БАП1801",
          "marks": [5, 5, 5]
          }
];

var rpad = function(str, length) {
    // js не поддерживает добавление нужного количества символов
    // справа от строки, т.е. аналога ljust из Python здесь нет
    str = str.toString(); // преобразование в строку
    while (str.length < length)
        str = str + ' '; // добавление пробела в конец строки
    return str; // когда все пробелы добавлены, возвратить строку
};

var printStudents = function(students){
    console.log(
        rpad("Имя", 15),
        rpad("Фамилия", 15),
        rpad("Группа", 8),
        rpad("Оценки", 20)
    );
    // был выведен заголовок таблицы
    for (var i = 0; i<=students.length-1; i++){
    // в цикле выводится каждый экземпляр студента
        console.log(
            rpad(students[i]['name'], 15),
            rpad(students[i]['surname'], 15),
            rpad(students[i]['group'], 8),
            rpad(students[i]['marks'], 20)
        );
    }
    console.log('\n'); // добавляется пустая строка в конце вывода
};

var sortByGroup = function(students) {
    let sorted_list = [];
    let group = prompt("Введите группу");

    for (var i = 0; i<=students.length-1; i++) {
        if (students[i]['group'] === group) {
            sorted_list.push(students[i]);
        }
    }

    return sorted_list;
}

var sortByMark = function(students) {
    let sorted_list = [];
    let target = 0

    while (true) {
        target = Number(prompt("Введите средний балл"));
        if (Number.isInteger(target) && target >= 1 && target <= 5) {
            break;
        }
        alert("Балл должен быть числом от 1 до 5")
    }

    for (var i = 0; i<=students.length-1; i++) {

        let avg = students[i]['marks'].reduce(
            (accum, current) => accum + current, 0
        );

        avg /= students[i]['marks'].length;
        avg = Math.floor(avg)

        if (avg >= target) {
            sorted_list.push(students[i]);
        }
    }

    return sorted_list;
}

console.log("Список студентов:")
printStudents(groupmates)
console.log("Для запуска введите следующие комманды:")
console.log("Сортировка студентов по группам: `printStudents(sortByGroup(groupmates))`")
console.log("Сортировка студентов по оценкам: `printStudents(sortByMark(groupmates))`")

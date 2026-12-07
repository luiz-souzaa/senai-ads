<?php

#Criar e mostrar todas as notas e depois mostrar média

$grade = [8, 5, 7, 10, 6];
$sum = 0;
foreach ($grade as $grade) {
    echo "$grade </br>";

    $sum += $grade;
}
$average = $sum / 5;
echo "A média é igual a : $average";

?>
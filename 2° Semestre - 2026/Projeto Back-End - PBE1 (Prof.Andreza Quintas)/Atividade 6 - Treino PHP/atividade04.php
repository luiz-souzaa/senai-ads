<?php

//Crie uma função para calcular a média

function average(int $grade1, int $grade2) {
    $average = ($grade1 + $grade2) / 2;
    
    if ($average >= 7) {
        $result = "A média do aluno é: $average. Aprovado!</br>";
    } else {
        $result = "A média do aluno é: $average. Reprovado!</br>";
    }

    echo $result;
    return $result;

}

average(4, 9);
?>
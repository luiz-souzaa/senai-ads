<?php
//Situação escolar

$name = "Luiz";     $grade = 9.2;

if ($grade){

    echo "Olá, $name, parabéns! Você foi aprovado com a nota $grade!";
}
elseif ($grade){

    echo "Olá, $name. Você está de recuperação com a nota $grade.";
}

else {
    
    echo "Olá, $name. Infelizmente você foi reprovado com a nota $grade.";
}

?>
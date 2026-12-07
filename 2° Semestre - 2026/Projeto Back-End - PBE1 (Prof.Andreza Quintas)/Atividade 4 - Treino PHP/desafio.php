<?php

//Desafio - Situação escolar
$name = "Luiz"; $score = 9.2;

if ($score >= 9){

    echo "Olá, $name. Parabéns! </br>Você foi aprovado com a nota $score! </br>Seu desempenho foi excelente.";
}

elseif ($score >= 7){

    echo "Olá, $name. Parabéns! </br>Você foi aprovado com a nota $score. </br>Seu desempenho foi bom.";
}

elseif ($score >= 5){
    
    echo "Olá, $name. </br>Infelizmente você foi reprovado com a nota $score. </br>Você está de recuperação.";
}

else {
    
    echo "Olá, $name. </br>Infelizmente você foi reprovado com a nota $score. </br>Você foi definitivamente reprovado.";
}
?>
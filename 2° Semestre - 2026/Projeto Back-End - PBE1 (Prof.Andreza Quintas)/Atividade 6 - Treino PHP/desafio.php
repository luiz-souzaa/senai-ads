<?php

//Crie uma função para calcular o desconto

function discount (int $original_price, int $discount_percentage){

    $discount_amount = ($original_price * $discount_percentage) / 100;
    $final_price = $original_price - $discount_amount;

    echo "O preço original é: R$ $original_price </br>";
    echo "O desconto aplicado é: R$ $discount_amount </br>";
    echo "O preço final com desconto é: R$ $final_price </br>";

    return $final_price;

}

discount (5000, 25);

?>
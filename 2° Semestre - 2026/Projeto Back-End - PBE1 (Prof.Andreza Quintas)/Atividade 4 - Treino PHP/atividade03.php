<?php

//Cadastro de produto
$product = "Escova de dentes";
$quantity = 5;

if ($quantity > 0){

    echo "O produto $product está disponível.</br>Quantidade em estoque: $quantity.";
}

else {

    echo "O produto $product não está disponível no momento.";
}
?>
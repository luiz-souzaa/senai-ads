<?php
//Sistema bancário

$name = "Luiz";    $balance = 1000.00;    $withdrawal = 500.00;

if ($balance >= $withdrawal){

    $balance -= $withdrawal;

    echo "Olá, $name, você realizou um saque de R$ $withdrawal. Seu saldo atual é R$ $balance.";
}

else{

echo "Olá, $name. Infelizmente você não possui saldo suficiente para realizar o saque de R$ $withdrawal. Seu saldo atual é R$ $balance.";
}
?>
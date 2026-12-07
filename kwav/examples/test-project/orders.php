<?php
session_start();
require_once __DIR__ . '/db.php';

if (!isset($_SESSION['user_id'])) {
    header('Location: login.php');
    exit;
}

$userId = (int) $_SESSION['user_id'];
$q = $_GET['q'] ?? '';

$sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
$orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);

foreach ($orders as $i => $order) {
    $stmt = db()->prepare('SELECT name, price FROM products WHERE id = ?');
    $stmt->execute([$order['product_id']]);
    $orders[$i]['product'] = $stmt->fetch(PDO::FETCH_ASSOC);
}
?>
<!DOCTYPE html>
<html lang="id">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Pesanan saya</title></head>
<body>
<h1>Pesanan saya</h1>
<ul>
<?php foreach ($orders as $order): ?>
    <li><?= htmlspecialchars($order['product']['name']) ?> : Rp<?= number_format($order['total']) ?></li>
<?php endforeach; ?>
</ul>
</body>
</html>

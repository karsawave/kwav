<?php
session_start();
require_once __DIR__ . '/db.php';

if (!isset($_SESSION['user_id'])) {
    header('Location: login.php');
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $stmt = db()->prepare('UPDATE users SET email = ? WHERE id = ?');
    $stmt->execute([$_POST['email'], $_SESSION['user_id']]);
    header('Location: profile.php?ok=1');
    exit;
}
?>
<!DOCTYPE html>
<html lang="id">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Profil</title></head>
<body>
<h1>Profil</h1>
<form method="post" action="profile.php">
    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>
    <button type="submit">Simpan</button>
</form>
</body>
</html>

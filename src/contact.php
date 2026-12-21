<?php
// Formulaire de devis Terraclosia : HTML classique, aucun service tiers.
// 1) sauvegarde CSV hors du dossier public, 2) e-mail, 3) redirection vers /merci/.
// Adresses dans contact.config.php (non versionné, modèle : contact.config.example.php).
// contact.php?test=1 : n'envoie qu'à l'adresse de test.
date_default_timezone_set('Europe/Paris');
$CFG = @include __DIR__ . '/contact.config.php';
$THANKS = 'merci/';

function back($code) {
  $path = parse_url($_SERVER['HTTP_REFERER'] ?? '', PHP_URL_PATH) ?: './';
  if (parse_url($_SERVER['HTTP_REFERER'] ?? '', PHP_URL_HOST) !== preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '')) $path = './';
  header('Location: ' . $path . '?erreur=' . $code . '#devisForm', true, 303); exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: ./', true, 303); exit; }
if (!empty($_POST['website'])) { header('Location: ' . $THANKS, true, 303); exit; }   // champ piège

function v($k, $max = 200) { $x = $_POST[$k] ?? ''; return is_string($x) ? mb_substr(trim(strip_tags($x)), 0, $max) : ''; }
$nom = v('nom', 80); $prenom = v('prenom', 80); $tel = v('telephone', 40); $email = v('email', 120);
$commune = v('commune', 80); $projet = v('projet', 60); $msg = v('message', 3000); $src = v('source', 80);
if ($nom === '' || $projet === '' || strlen(preg_replace('/\D/', '', $tel)) < 10) back('champs');
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) back('email');

// 1) Sauvegarde avant tout envoi (cellules neutralisées contre les formules Excel)
function cell($x) { $x = str_replace(["\r", "\n"], ' ', $x); return preg_match('/^[=+\-@\t]/', $x) ? "'" . $x : $x; }
$csv = is_array($CFG) && !empty($CFG['csv']) ? $CFG['csv'] : dirname($_SERVER['DOCUMENT_ROOT'] ?? __DIR__) . '/leads_terraclosia.csv';
$saved = false;
if ($fh = @fopen($csv, 'a')) {
  flock($fh, LOCK_EX);
  if (ftell($fh) === 0 && fstat($fh)['size'] === 0) fputcsv($fh, ['date', 'nom', 'prenom', 'telephone', 'email', 'commune', 'projet', 'message', 'page'], ';', '"', '');
  $saved = (bool) fputcsv($fh, array_map('cell', [date('Y-m-d H:i:s'), $nom, $prenom, $tel, $email, $commune, $projet, $msg, $src]), ';', '"', '');
  flock($fh, LOCK_UN); fclose($fh); @chmod($csv, 0600);
}
if (!$saved) error_log('terraclosia contact.php : sauvegarde CSV impossible');

// 2) E-mail
$sent = false;
if (is_array($CFG) && !empty($CFG['dest']) && !empty($CFG['from'])) {
  $test = isset($_GET['test']) && !empty($CFG['test']);
  $one = fn($x) => str_replace(["\r", "\n"], ' ', $x);
  $body = "Nouvelle demande de devis depuis le site Terraclosia\n\nNom       : $nom $prenom\nTéléphone : $tel\nE-mail    : $email\nCommune   : $commune\nProjet    : $projet\nPage      : $src\n\nMessage :\n$msg\n";
  $h = 'From: Site Terraclosia <' . $CFG['from'] . ">\r\n" . ($email ? 'Reply-To: ' . $one($email) . "\r\n" : '')
     . (!$test && !empty($CFG['bcc']) ? 'Bcc: ' . $CFG['bcc'] . "\r\n" : '') . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
  $sujet = ($test ? '[TEST] ' : '') . 'Demande de devis : ' . $projet . ' - ' . $one("$nom $prenom") . ($commune ? " ($commune)" : '');
  $sent = @mail($test ? $CFG['test'] : $CFG['dest'], '=?UTF-8?B?' . base64_encode($sujet) . '?=', $body, $h, '-f' . $CFG['from']);
}
if (!$sent) error_log('terraclosia contact.php : e-mail non parti');
if (!$sent && !$saved) back('envoi');   // rien n'est enregistré : on le dit au visiteur

// 3) Page de remerciement (elle pousse generate_lead dans le dataLayer)
header('Location: ' . $THANKS . '?' . http_build_query(['source' => $src, 'projet' => $projet]), true, 303);

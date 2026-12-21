<?php
// Copier en contact.config.php (jamais dans git) et remplir. À déposer à côté de contact.php.
return [
  'dest' => '',   // boîte de Kevin qui reçoit les demandes
  'bcc'  => '',   // copie cachée agence
  'test' => '',   // destinataire quand on poste sur contact.php?test=1
  'from' => 'no-reply@terraclosia.fr',   // domaine avec SPF et DKIM valides
  // 'csv' => '/home/COMPTE/leads_terraclosia.csv',
];

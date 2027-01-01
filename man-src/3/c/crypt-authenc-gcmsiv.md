---
title: "Crypt::AuthEnc::GCMSIV(3)"
name: "crypt-authenc-gcmsiv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-gcmsiv/"
description: "Crypt::AuthEnc::GCMSIV – Authenticated encryption in AES-GCM-SIV mode (RFC 8452)"
---

<p>Crypt::AuthEnc::GCMSIV – Authenticated encryption in AES-GCM-SIV mode (RFC 8452)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::AuthEnc::GCMSIV qw( gcm_siv_encrypt_authenticate gcm_siv_decrypt_verify );
  my $ciphertext = gcm_siv_encrypt_authenticate('AES', $key, $nonce, $adata, $plaintext);
  my $plaintext  = gcm_siv_decrypt_verify('AES', $key, $nonce, $adata, $ciphertext); # undef on failure</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.090</i></p>
<p>AES-GCM-SIV is a nonce-misuse-resistant authenticated encryption scheme defined in RFC 8452 &lt;https://www.rfc-editor.org/rfc/rfc8452&gt;. Reusing a nonce with the same key no longer reveals the plaintext or the authentication key; it only reveals whether the same (plaintext, AAD) pair was encrypted twice.</p>
<p>The output of &quot;gcm_siv_encrypt_authenticate&quot; is the ciphertext with a 16-byte authentication tag appended (total output length is &quot;length($plaintext) + 16&quot;).</p>
<p>GCM-SIV is defined only for 128-bit block ciphers (i.e. AES); the nonce must be exactly 12 bytes long and the key must be 16 or 32 bytes (AES-128 / AES-256).</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::GCMSIV qw( gcm_siv_encrypt_authenticate gcm_siv_decrypt_verify );
</pre> <h2>FUNCTIONS</h2> <h3>gcm_siv_encrypt_authenticate</h3>
<pre>  my $ciphertext = gcm_siv_encrypt_authenticate($cipher, $key, $nonce, $adata, $plaintext);
  # $cipher    ... [string] cipher name (must be 'AES')
  # $key       ... [binary string] 16- or 32-byte key
  # $nonce     ... [binary string] 12-byte nonce
  # $adata     ... [binary string | undef] optional associated data
  # $plaintext ... [binary string] plaintext to encrypt
</pre>
<p>Returns a string of &quot;length($plaintext) + 16&quot; bytes: ciphertext followed by the 16-byte authentication tag.</p>
<p>The required string/buffer arguments must be plain scalars; $adata may be &quot;undef&quot; to indicate no associated data. String-overloaded objects are accepted.</p> <h3>gcm_siv_decrypt_verify</h3>
<pre>  my $plaintext = gcm_siv_decrypt_verify($cipher, $key, $nonce, $adata, $ciphertext);
  # $cipher     ... [string] cipher name (must be 'AES')
  # $key        ... [binary string] 16- or 32-byte key
  # $nonce      ... [binary string] 12-byte nonce
  # $adata      ... [binary string | undef] optional associated data (must match the value used during encryption)
  # $ciphertext ... [binary string] ciphertext with 16-byte tag appended
</pre>
<p>Returns the plaintext on success, or &quot;undef&quot; if authentication fails. Malformed input shorter than 16 bytes croaks because it cannot contain the required appended tag.</p> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::GCM, Crypt::AuthEnc::SIV</li> <li>RFC 8452 &lt;https://www.rfc-editor.org/rfc/rfc8452&gt;</li>
</ul>

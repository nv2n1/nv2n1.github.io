---
title: "Crypt::AuthEnc::SIV(3)"
name: "crypt-authenc-siv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-siv/"
description: "Crypt::AuthEnc::SIV – Authenticated encryption in SIV mode"
---

<p>Crypt::AuthEnc::SIV – Authenticated encryption in SIV mode</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::AuthEnc::SIV qw( siv_encrypt_authenticate siv_decrypt_verify );
  my $ciphertext = siv_encrypt_authenticate('AES', $key, $plaintext);
  my $ciphertext = siv_encrypt_authenticate('AES', $key, $plaintext, $adata);
  my $ciphertext = siv_encrypt_authenticate('AES', $key, $plaintext, [$ad1, $ad2, ...]);
  my $plaintext = siv_decrypt_verify('AES', $key, $ciphertext);
  my $plaintext = siv_decrypt_verify('AES', $key, $ciphertext, $adata);
  my $plaintext = siv_decrypt_verify('AES', $key, $ciphertext, [$ad1, $ad2, ...]); # undef on failure</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p>
<p>SIV (Synthetic IV) is a deterministic authenticated encryption scheme defined in RFC 5297 &lt;https://www.rfc-editor.org/rfc/rfc5297&gt;. Unlike nonce-based modes, SIV derives the authentication tag (the IV) synthetically from the key, associated data, and plaintext, making it nonce-misuse resistant.</p>
<p>The output of &quot;siv_encrypt_authenticate&quot; is the 16-byte SIV tag prepended to the ciphertext (total output length is &quot;length($plaintext) + 16&quot;).</p>
<p><b>BEWARE:</b> SIV requires a key that is twice the length of the underlying cipher key (e.g. 256 bits for AES-128-SIV, 512 bits for AES-256-SIV).</p>
<p>If you pass associated data as an arrayref, at most 126 components are accepted.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::SIV qw( siv_encrypt_authenticate siv_decrypt_verify );
</pre> <h2>FUNCTIONS</h2> <h3>siv_encrypt_authenticate</h3>
<pre>  my $ciphertext = siv_encrypt_authenticate($cipher, $key, $plaintext);
  #or
  my $ciphertext = siv_encrypt_authenticate($cipher, $key, $plaintext, $adata);
  #or
  my $ciphertext = siv_encrypt_authenticate($cipher, $key, $plaintext, [$ad1, $ad2, ...]);
  # $cipher    ... [string] cipher name (e.g. 'AES')
  # $key       ... [binary string] key (must be double the cipher's standard key length)
  # $plaintext ... [binary string] plaintext to encrypt
  # $adata     ... [binary string | arrayref] optional associated data: a scalar string or an arrayref of up to 126 string/buffer scalars
</pre>
<p>Returns a string of &quot;length($plaintext) + 16&quot; bytes (16-byte SIV tag prepended to ciphertext).</p>
<p>The required $key and $plaintext arguments must be string/buffer scalars. If $adata is given as a scalar, it must also be a string/buffer scalar. If it is given as an arrayref, each defined element must be a string/buffer scalar. String-overloaded objects are accepted.</p> <h3>siv_decrypt_verify</h3>
<pre>  my $plaintext = siv_decrypt_verify($cipher, $key, $ciphertext);
  #or
  my $plaintext = siv_decrypt_verify($cipher, $key, $ciphertext, $adata);
  #or
  my $plaintext = siv_decrypt_verify($cipher, $key, $ciphertext, [$ad1, $ad2, ...]);
  # $cipher     ... [string] cipher name (e.g. 'AES')
  # $key        ... [binary string] key (must be double the cipher's standard key length)
  # $ciphertext ... [binary string] ciphertext with 16-byte SIV tag prepended
  # $adata      ... [binary string | arrayref] optional associated data: a scalar string or an arrayref of up to 126 string/buffer scalars
</pre>
<p>Returns the plaintext on success, or &quot;undef&quot; if authentication fails. Malformed ciphertext shorter than 16 bytes croaks because it cannot contain the required prepended SIV tag.</p>
<p>The required $key and $ciphertext arguments must be string/buffer scalars. If $adata is given as a scalar, it must also be a string/buffer scalar. If it is given as an arrayref, each defined element must be a string/buffer scalar. String-overloaded objects are accepted.</p> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::EAX, Crypt::AuthEnc::GCM</li> <li>RFC 5297 &lt;https://www.rfc-editor.org/rfc/rfc5297&gt;</li>
</ul>

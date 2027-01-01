---
title: "Crypt::AuthEnc::ChaCha20Poly1305(3)"
name: "crypt-authenc-chacha20poly1305"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-chacha20poly1305/"
description: "Crypt::AuthEnc::ChaCha20Poly1305 – Authenticated encryption in ChaCha20-Poly1305 mode"
---

<p>Crypt::AuthEnc::ChaCha20Poly1305 – Authenticated encryption in ChaCha20-Poly1305 mode</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 use Crypt::AuthEnc::ChaCha20Poly1305;
 my $key = '...';
 my $nonce = '...';
 my $expected_tag = '...';
 # encrypt and authenticate
 my $ae_enc = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key, $nonce);
 $ae_enc-&gt;adata_add('additional_authenticated_data1');
 $ae_enc-&gt;adata_add('additional_authenticated_data2');
 my $ct = $ae_enc-&gt;encrypt_add('data1');
 $ct .= $ae_enc-&gt;encrypt_add('data2');
 $ct .= $ae_enc-&gt;encrypt_add('data3');
 my $tag = $ae_enc-&gt;encrypt_done();
 # decrypt and verify
 my $ae_dec = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key, $nonce);
 $ae_dec-&gt;adata_add('additional_authenticated_data1');
 $ae_dec-&gt;adata_add('additional_authenticated_data2');
 my $pt = $ae_dec-&gt;decrypt_add('ciphertext1');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext2');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext3');
 $ae_dec-&gt;decrypt_done($expected_tag) or die "decrypt failed"; # constant-time tag check
 #or, if you need the computed tag, compare it with slow_eq from Crypt::Misc
 #(Perl's 'eq' is not constant-time and leaks timing information)
 my $computed_tag = $ae_dec-&gt;decrypt_done();
 die "decrypt failed" unless Crypt::Misc::slow_eq($computed_tag, $expected_tag);
 ### functional interface
 use Crypt::AuthEnc::ChaCha20Poly1305 qw(chacha20poly1305_encrypt_authenticate chacha20poly1305_decrypt_verify);
 my $key = '...';
 my $nonce = '...';
 my $adata = '...';
 my $plaintext = '...';
 my ($ciphertext, $tag) = chacha20poly1305_encrypt_authenticate($key, $nonce, $adata, $plaintext);
 my $decrypted = chacha20poly1305_decrypt_verify($key, $nonce, $adata, $ciphertext, $tag);</code></pre><h2>DESCRIPTION</h2>
<p>Provides authenticated encryption with ChaCha20-Poly1305 as defined in RFC 7539 &lt;https://www.rfc-editor.org/rfc/rfc7539&gt;.</p>
<p>This is a stateful API. Build one message by calling, in order: &quot;new&quot; or &quot;set_iv&quot;, optional &quot;adata_add&quot;, zero or more &quot;encrypt_add&quot; or &quot;decrypt_add&quot; calls, then &quot;encrypt_done&quot; or &quot;decrypt_done&quot;.</p>
<p>Use a fresh object per message. If you construct with new($key) you must call set_iv($iv) before adding AAD or processing plaintext/ciphertext. When verifying, decrypt_done($expected_tag) is the safer one-step form; decrypt_done() without arguments only returns the calculated tag. The first &quot;encrypt_done&quot; / &quot;decrypt_done&quot; call finalizes the object. After that, further &quot;set_iv&quot;, &quot;set_iv_rfc7905&quot;, &quot;adata_add&quot;, &quot;encrypt_add&quot;, &quot;decrypt_add&quot;, &quot;encrypt_done&quot;, and &quot;decrypt_done&quot; calls croak.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::ChaCha20Poly1305 qw(chacha20poly1305_encrypt_authenticate chacha20poly1305_decrypt_verify);
</pre> <h2>FUNCTIONS</h2> <h3>chacha20poly1305_encrypt_authenticate</h3>
<pre> my ($ciphertext, $tag) = chacha20poly1305_encrypt_authenticate($key, $nonce, $adata, $plaintext);
 # $key ..... [binary string] key of proper length (128 or 256 bits / 16 or 32 bytes)
 # $nonce ... [binary string] nonce (64 or 96 bits / 8 or 12 bytes)
 # $adata ... [binary string] additional authenticated data (optional)
</pre> <h3>chacha20poly1305_decrypt_verify</h3>
<pre> my $plaintext = chacha20poly1305_decrypt_verify($key, $nonce, $adata, $ciphertext, $tag);
 # on error returns undef
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $ae is an existing AEAD object created via &quot;new&quot;, for example:</p>

<pre> my $ae = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key, $nonce);
</pre> <h3>new</h3>
<pre> my $ae = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key, $nonce);
 #or
 my $ae = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key);
 # $key ..... [binary string] encryption key of proper length (128 or 256 bits / 16 or 32 bytes)
 # $nonce ... [binary string] nonce (64 or 96 bits / 8 or 12 bytes)
</pre> <h3>adata_add</h3>
<p>Add <b>additional authenticated data</b>. Can be called only before the first &quot;encrypt_add&quot; or &quot;decrypt_add&quot;. Returns the object itself (for chaining).</p>

<pre> $ae-&gt;adata_add($aad_data);                     # can be called multiple times
</pre> <h3>encrypt_add</h3>
<p>Returns a binary string of ciphertext (raw bytes).</p>

<pre> my $ciphertext = $ae-&gt;encrypt_add($data);      # can be called multiple times
</pre> <h3>encrypt_done</h3>
<p>Returns the authentication tag as a binary string (raw bytes). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;encrypt_done();                 # returns $tag value
</pre> <h3>decrypt_add</h3>
<p>Returns a binary string of plaintext (raw bytes).</p>

<pre> my $plaintext = $ae-&gt;decrypt_add($ciphertext); # can be called multiple times
</pre> <h3>decrypt_done</h3>
<p>Without argument returns the computed tag as a binary string. With $tag argument returns 1 (success) or 0 (failure). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;decrypt_done;           # returns $tag value
 #or
 my $result = $ae-&gt;decrypt_done($tag);  # returns 1 (success) or 0 (failure)
</pre> <h3>set_iv</h3>
<pre> my $ae = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key)-&gt;set_iv($nonce);
 # $nonce ... [binary string] nonce (64 or 96 bits / 8 or 12 bytes)
</pre>
<p>Call &quot;set_iv&quot; before the first &quot;adata_add&quot;, &quot;encrypt_add&quot;, or &quot;decrypt_add&quot; for a message.</p> <h3>set_iv_rfc7905</h3>
<p>See RFC 7905 &lt;https://www.rfc-editor.org/rfc/rfc7905&gt;.</p>

<pre> my $ae = Crypt::AuthEnc::ChaCha20Poly1305-&gt;new($key)-&gt;set_iv_rfc7905($nonce, $seqnum);
 # $nonce ... [binary string] nonce (96 bits / 12 bytes)
 # $seqnum .. [integer] 64-bit integer (sequence number)
</pre> <h3>clone</h3>
<p>Returns a copy of the AEAD object in its current state.</p>

<pre> my $ae_new = $ae-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::XChaCha20Poly1305, Crypt::AuthEnc::GCM, Crypt::AuthEnc::CCM, Crypt::AuthEnc::EAX, Crypt::AuthEnc::OCB</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7539&gt;</li>
</ul>

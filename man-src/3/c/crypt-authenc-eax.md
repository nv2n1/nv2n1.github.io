---
title: "Crypt::AuthEnc::EAX(3)"
name: "crypt-authenc-eax"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-eax/"
description: "Crypt::AuthEnc::EAX – Authenticated encryption in EAX mode"
---

<p>Crypt::AuthEnc::EAX – Authenticated encryption in EAX mode</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 use Crypt::AuthEnc::EAX;
 my $key = '...';
 my $nonce = '...';
 my $expected_tag = '...';
 # encrypt and authenticate
 my $ae_enc = Crypt::AuthEnc::EAX-&gt;new("AES", $key, $nonce);
 $ae_enc-&gt;adata_add('additional_authenticated_data1');
 $ae_enc-&gt;adata_add('additional_authenticated_data2');
 my $ct = $ae_enc-&gt;encrypt_add('data1');
 $ct .= $ae_enc-&gt;encrypt_add('data2');
 $ct .= $ae_enc-&gt;encrypt_add('data3');
 my $tag = $ae_enc-&gt;encrypt_done();
 # decrypt and verify
 my $ae_dec = Crypt::AuthEnc::EAX-&gt;new("AES", $key, $nonce);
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
 use Crypt::AuthEnc::EAX qw(eax_encrypt_authenticate eax_decrypt_verify);
 my $key = '...';
 my $nonce = '...';
 my $adata = '...';
 my $plaintext = '...';
 my ($ciphertext, $tag) = eax_encrypt_authenticate('AES', $key, $nonce, $adata, $plaintext);
 my $decrypted = eax_decrypt_verify('AES', $key, $nonce, $adata, $ciphertext, $tag);</code></pre><h2>DESCRIPTION</h2>
<p>EAX is a mode that requires a cipher, CTR and OMAC support and provides encryption and authentication. It is initialized with a random IV that can be shared publicly, additional authenticated data which can be fixed and public, and a random secret symmetric key.</p>
<p>This is a stateful API. Build one message by calling, in order: &quot;new&quot;, optional extra &quot;adata_add&quot;, zero or more &quot;encrypt_add&quot; or &quot;decrypt_add&quot; calls, then &quot;encrypt_done&quot; or &quot;decrypt_done&quot;.</p>
<p>Use a fresh object per message. The optional $adata argument to &quot;new&quot; is equivalent to adding initial AAD before processing any payload. When verifying, decrypt_done($expected_tag) is the safer one-step form; decrypt_done() without arguments only returns the calculated tag. The first &quot;encrypt_done&quot; / &quot;decrypt_done&quot; call finalizes the object. After that, further &quot;adata_add&quot;, &quot;encrypt_add&quot;, &quot;decrypt_add&quot;, &quot;encrypt_done&quot;, and &quot;decrypt_done&quot; calls croak.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::EAX qw(eax_encrypt_authenticate eax_decrypt_verify);
</pre> <h2>FUNCTIONS</h2> <h3>eax_encrypt_authenticate</h3>
<pre> my ($ciphertext, $tag) = eax_encrypt_authenticate($cipher, $key, $nonce, $adata, $plaintext);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] AES key of proper length (128/192/256 bits)
 # $nonce ... [binary string] unique nonce (no need to keep it secret)
 # $adata ... [binary string] additional authenticated data
</pre> <h3>eax_decrypt_verify</h3>
<pre> my $plaintext = eax_decrypt_verify($cipher, $key, $nonce, $adata, $ciphertext, $tag);
 # on error returns undef
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $ae is an existing AEAD object created via &quot;new&quot;, for example:</p>

<pre> my $ae = Crypt::AuthEnc::EAX-&gt;new($cipher, $key, $nonce);
</pre> <h3>new</h3>
<pre> my $ae = Crypt::AuthEnc::EAX-&gt;new($cipher, $key, $nonce);
 #or
 my $ae = Crypt::AuthEnc::EAX-&gt;new($cipher, $key, $nonce, $adata);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] AES key of proper length (128/192/256 bits)
 # $nonce ... [binary string] unique nonce (no need to keep it secret)
 # $adata ... [binary string] additional authenticated data (optional)
</pre> <h3>adata_add</h3>
<p>Can be called only before the first &quot;encrypt_add&quot; or &quot;decrypt_add&quot;. Returns the object itself (for chaining).</p>

<pre> $ae-&gt;adata_add($adata);                        # can be called multiple times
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
</pre> <h3>clone</h3>
<p>Returns a copy of the AEAD object in its current state.</p>

<pre> my $ae_new = $ae-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::CCM, Crypt::AuthEnc::GCM, Crypt::AuthEnc::OCB</li> <li>&lt;https://en.wikipedia.org/wiki/EAX_mode&gt;</li> <li>&lt;https://web.cs.ucdavis.edu/~rogaway/papers/eax.pdf&gt;</li>
</ul>

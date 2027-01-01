---
title: "Crypt::AuthEnc::GCM(3)"
name: "crypt-authenc-gcm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-gcm/"
description: "Crypt::AuthEnc::GCM – Authenticated encryption in GCM mode"
---

<p>Crypt::AuthEnc::GCM – Authenticated encryption in GCM mode</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 use Crypt::AuthEnc::GCM;
 my $key = '...';
 my $iv = '...';
 my $expected_tag = '...';
 # encrypt and authenticate
 my $ae_enc = Crypt::AuthEnc::GCM-&gt;new("AES", $key, $iv);
 $ae_enc-&gt;adata_add('additional_authenticated_data1');
 $ae_enc-&gt;adata_add('additional_authenticated_data2');
 my $ct = $ae_enc-&gt;encrypt_add('data1');
 $ct .= $ae_enc-&gt;encrypt_add('data2');
 $ct .= $ae_enc-&gt;encrypt_add('data3');
 my $tag = $ae_enc-&gt;encrypt_done();
 # decrypt and verify
 my $ae_dec = Crypt::AuthEnc::GCM-&gt;new("AES", $key, $iv);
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
 use Crypt::AuthEnc::GCM qw(gcm_encrypt_authenticate gcm_decrypt_verify);
 my $key = '...';
 my $iv = '...';
 my $adata = '...';
 my $plaintext = '...';
 my ($ciphertext, $tag) = gcm_encrypt_authenticate('AES', $key, $iv, $adata, $plaintext);
 my $decrypted = gcm_decrypt_verify('AES', $key, $iv, $adata, $ciphertext, $tag);</code></pre><h2>DESCRIPTION</h2>
<p>Galois/Counter Mode (GCM) - provides encryption and authentication.</p>
<p>Use a fresh object per message unless you intentionally reuse the same key via &quot;reset&quot;. The normal call order is: &quot;new&quot;, one or more &quot;iv_add&quot; calls, optional &quot;adata_add&quot; calls, zero or more &quot;encrypt_add&quot; / &quot;decrypt_add&quot; calls, then &quot;encrypt_done&quot; / &quot;decrypt_done&quot;. The first &quot;encrypt_done&quot; / &quot;decrypt_done&quot; call finalizes the object. After that, further &quot;iv_add&quot;, &quot;adata_add&quot;, &quot;encrypt_add&quot;, &quot;decrypt_add&quot;, &quot;encrypt_done&quot;, and &quot;decrypt_done&quot; calls croak until you call &quot;reset&quot;.</p>
<p>If you construct with &quot;new($cipher, $key)&quot;, you must provide the IV via &quot;iv_add&quot; before adding authenticated data or payload data. After &quot;reset&quot;, start a new message with the same key by supplying the IV again, and re-add AAD if needed.</p>
<p>When verifying, decrypt_done($expected_tag) is the safer form. The no-argument form of &quot;decrypt_done&quot; only returns the computed tag.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::GCM qw(gcm_encrypt_authenticate gcm_decrypt_verify);
</pre> <h2>FUNCTIONS</h2> <h3>gcm_encrypt_authenticate</h3>
<pre> my ($ciphertext, $tag) = gcm_encrypt_authenticate($cipher, $key, $iv, $adata, $plaintext);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] AES key of proper length (128/192/256 bits)
 # $iv ...... [binary string] initialization vector
 # $adata ... [binary string] additional authenticated data
</pre> <h3>gcm_decrypt_verify</h3>
<pre> my $plaintext = gcm_decrypt_verify($cipher, $key, $iv, $adata, $ciphertext, $tag);
 # on error returns undef
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $ae is an existing AEAD object created via &quot;new&quot;, for example:</p>

<pre> my $ae = Crypt::AuthEnc::GCM-&gt;new($cipher, $key, $iv);
</pre> <h3>new</h3>
<pre> my $ae = Crypt::AuthEnc::GCM-&gt;new($cipher, $key);
 #or
 my $ae = Crypt::AuthEnc::GCM-&gt;new($cipher, $key, $iv);
 # $cipher .. [string] 'AES' or name of any other cipher
 # $key ..... [binary string] encryption key of proper length
 # $iv ...... [binary string] initialization vector (optional, you can set it later via iv_add method)
</pre> <h3>iv_add</h3>
<p>Set initialization vector (IV). Multiple calls are concatenated to form the full IV (the data is appended, not replaced). Returns the object itself.</p>

<pre> $ae-&gt;iv_add($iv_data);                        # can be called multiple times before AAD/payload
</pre>
<p>Call &quot;iv_add&quot; before the first &quot;adata_add&quot;, &quot;encrypt_add&quot;, or &quot;decrypt_add&quot;. If you reuse the object via &quot;reset&quot;, provide the IV again for the new message.</p> <h3>adata_add</h3>
<p>Add <b>additional authenticated data</b>. Can be called <b>after</b> all &quot;iv_add&quot; calls but before the first &quot;encrypt_add&quot; or &quot;decrypt_add&quot;. Returns the object itself (for chaining).</p>

<pre> $ae-&gt;adata_add($aad_data);                    # can be called multiple times
</pre> <h3>encrypt_add</h3>
<p>Returns a binary string of ciphertext (raw bytes).</p>

<pre> my $ciphertext = $ae-&gt;encrypt_add($data);     # can be called multiple times
</pre> <h3>encrypt_done</h3>
<p>Returns the authentication tag as a binary string (raw bytes). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;encrypt_done();                # returns $tag value
</pre> <h3>decrypt_add</h3>
<p>Returns a binary string of plaintext (raw bytes).</p>

<pre> my $plaintext = $ae-&gt;decrypt_add($ciphertext); # can be called multiple times
</pre> <h3>decrypt_done</h3>
<p>Without argument returns the computed tag as a binary string. With $tag argument returns 1 (success) or 0 (failure). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;decrypt_done;           # returns $tag value
 #or
 my $result = $ae-&gt;decrypt_done($tag);  # returns 1 (success) or 0 (failure)
</pre>
<p>Use the decrypt_done($tag) form for authentication checks. The no-argument form only returns the computed tag.</p> <h3>reset</h3>
<pre> $ae-&gt;reset;
</pre>
<p>Start a new message with the same key. After &quot;reset&quot;, call &quot;iv_add&quot; again, then &quot;adata_add&quot; if needed, before processing payload data. &quot;reset&quot; also clears the finalized state set by &quot;encrypt_done&quot; / &quot;decrypt_done&quot;.</p> <h3>clone</h3>
<p>Returns a copy of the AEAD object in its current state.</p>

<pre> my $ae_new = $ae-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::CCM, Crypt::AuthEnc::EAX, Crypt::AuthEnc::OCB</li> <li>&lt;https://en.wikipedia.org/wiki/Galois/Counter_Mode&gt;</li> <li>&lt;https://csrc.nist.gov/pubs/sp/800/38/d/final&gt;</li>
</ul>

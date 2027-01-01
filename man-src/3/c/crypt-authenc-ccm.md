---
title: "Crypt::AuthEnc::CCM(3)"
name: "crypt-authenc-ccm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-ccm/"
description: "Crypt::AuthEnc::CCM – Authenticated encryption in CCM mode"
---

<p>Crypt::AuthEnc::CCM – Authenticated encryption in CCM mode</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 use Crypt::AuthEnc::CCM;
 my $key = '...';
 my $nonce = '...';
 my $adata = '...';
 my $tag_len = 16;
 my $pt_len = 15;
 my $expected_tag = '...';
 # encrypt and authenticate
 my $ae_enc = Crypt::AuthEnc::CCM-&gt;new("AES", $key, $nonce, $adata, $tag_len, $pt_len);
 my $ct = $ae_enc-&gt;encrypt_add('data1');
 $ct .= $ae_enc-&gt;encrypt_add('data2');
 $ct .= $ae_enc-&gt;encrypt_add('data3');
 my $tag = $ae_enc-&gt;encrypt_done();
 # decrypt and verify
 my $ae_dec = Crypt::AuthEnc::CCM-&gt;new("AES", $key, $nonce, $adata, $tag_len, $pt_len);
 my $pt = $ae_dec-&gt;decrypt_add('ciphertext1');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext2');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext3');
 $ae_dec-&gt;decrypt_done($expected_tag) or die "decrypt failed"; # constant-time tag check
 #or, if you need the computed tag, compare it with slow_eq from Crypt::Misc
 #(Perl's 'eq' is not constant-time and leaks timing information)
 my $computed_tag = $ae_dec-&gt;decrypt_done();
 die "decrypt failed" unless Crypt::Misc::slow_eq($computed_tag, $expected_tag);
 ### functional interface
 use Crypt::AuthEnc::CCM qw(ccm_encrypt_authenticate ccm_decrypt_verify);
 my $key = '...';
 my $nonce = '...';
 my $adata = '...';
 my $plaintext = '...';
 my $tag_len = 16;
 my ($ciphertext, $tag) = ccm_encrypt_authenticate('AES', $key, $nonce, $adata, $tag_len, $plaintext);
 my $decrypted = ccm_decrypt_verify('AES', $key, $nonce, $adata, $ciphertext, $tag);</code></pre><h2>DESCRIPTION</h2>
<p>CCM is an encrypt+authenticate mode that is built around using AES (or any 16-byte cipher) as a primitive. Unlike EAX and OCB mode, it is only meant for packet mode where the length of the input is known in advance.</p>
<p>Use a fresh object per message. The OO constructor requires all per-message parameters up front: key, nonce, associated data, tag length, and the exact total plaintext/ciphertext length that will be processed by &quot;encrypt_add&quot; / &quot;decrypt_add&quot;. If you have no associated data in OO mode, pass ''.</p>
<p>When verifying, decrypt_done($expected_tag) is the safer form. The no-argument form of &quot;decrypt_done&quot; only returns the computed tag. The first &quot;encrypt_done&quot; / &quot;decrypt_done&quot; call finalizes the object. After that, further &quot;encrypt_add&quot;, &quot;decrypt_add&quot;, &quot;encrypt_done&quot;, and &quot;decrypt_done&quot; calls croak.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre> use Crypt::AuthEnc::CCM qw(ccm_encrypt_authenticate ccm_decrypt_verify);
</pre> <h2>FUNCTIONS</h2> <h3>ccm_encrypt_authenticate</h3>
<pre> my ($ciphertext, $tag) = ccm_encrypt_authenticate($cipher, $key, $nonce, $adata, $tag_len, $plaintext);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] key of proper length (e.g. 128/192/256 bits for AES)
 # $nonce ... [binary string] unique nonce/salt (no need to keep it secret)
 # $adata ... [binary string] additional authenticated data (C&lt;undef&gt; is treated the same as C&lt;''&gt;)
 # $tag_len . [integer] required length of output tag
</pre>
<p>CCM parameters should follow &lt;https://csrc.nist.gov/pubs/sp/800/38/c/final&gt;</p>

<pre> # tag length:   4, 6, 8, 10, 12, 14, 16 (reasonable minimum is 8)
 # nonce length: 7, 8, 9, 10, 11, 12, 13 (if you are not sure, use 11)
 # BEWARE nonce length determines max. enc/dec data size: max_data_size = 2^(8*(15-nonce_len))
</pre>
<p>The functional helper normalizes out-of-range $tag_len values to 16.</p> <h3>ccm_decrypt_verify</h3>
<pre> my $plaintext = ccm_decrypt_verify($cipher, $key, $nonce, $adata, $ciphertext, $tag);
 # on error returns undef
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $ae is an existing AEAD object created via &quot;new&quot;, for example:</p>

<pre> my $ae = Crypt::AuthEnc::CCM-&gt;new($cipher, $key, $nonce, $adata, $pt_len);
</pre> <h3>new</h3>
<pre> my $ae = Crypt::AuthEnc::CCM-&gt;new($cipher, $key, $nonce, $adata, $tag_len, $pt_len);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] key of proper length (e.g. 128/192/256 bits for AES)
 # $nonce ... [binary string] unique nonce/salt (no need to keep it secret)
 # $adata ... [binary string] additional authenticated data; must be a defined string scalar, use C&lt;''&gt; if none
 # $tag_len . [integer] tag length in bytes, validated as 1..16
 # $pt_len .. [integer] exact total plaintext/ciphertext length to encrypt/decrypt; must be &gt;= 0
</pre> <h3>encrypt_add</h3>
<p>Returns a binary string of ciphertext (raw bytes).</p>

<pre> my $ciphertext = $ae-&gt;encrypt_add($data);     # can be called multiple times
</pre> <h3>encrypt_done</h3>
<p>Returns the authentication tag as a binary string (raw bytes). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;encrypt_done;                  # returns $tag value
</pre> <h3>decrypt_add</h3>
<p>Returns a binary string of plaintext (raw bytes).</p>

<pre> my $plaintext = $ae-&gt;decrypt_add($ciphertext); # can be called multiple times
</pre> <h3>decrypt_done</h3>
<p>Without argument returns the computed tag as a binary string. With $tag argument returns 1 (success) or 0 (failure). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;decrypt_done;           # returns $tag value
 #or
 my $result = $ae-&gt;decrypt_done($tag);  # returns 1 (success) or 0 (failure)
</pre>
<p>Use the decrypt_done($tag) form for authentication checks. The no-argument form only returns the computed tag.</p> <h3>clone</h3>
<p>Returns a copy of the AEAD object in its current state.</p>

<pre> my $ae_new = $ae-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::EAX, Crypt::AuthEnc::GCM, Crypt::AuthEnc::OCB</li> <li>&lt;https://en.wikipedia.org/wiki/CCM_mode&gt;</li>
</ul>

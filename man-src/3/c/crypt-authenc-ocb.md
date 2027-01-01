---
title: "Crypt::AuthEnc::OCB(3)"
name: "crypt-authenc-ocb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-authenc-ocb/"
description: "Crypt::AuthEnc::OCB – Authenticated encryption in OCBv3 mode"
---

<p>Crypt::AuthEnc::OCB – Authenticated encryption in OCBv3 mode</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 use Crypt::AuthEnc::OCB;
 my $key = '...';
 my $nonce = '...';
 my $tag_len = 16;
 my $expected_tag = '...';
 # encrypt and authenticate
 my $ae_enc = Crypt::AuthEnc::OCB-&gt;new("AES", $key, $nonce, $tag_len);
 $ae_enc-&gt;adata_add('additional_authenticated_data1');
 $ae_enc-&gt;adata_add('additional_authenticated_data2');
 my $ct = $ae_enc-&gt;encrypt_add('data1');
 $ct .= $ae_enc-&gt;encrypt_add('data2');
 $ct .= $ae_enc-&gt;encrypt_add('data3');
 $ct .= $ae_enc-&gt;encrypt_last('rest of data');
 my $tag = $ae_enc-&gt;encrypt_done();
 # decrypt and verify
 my $ae_dec = Crypt::AuthEnc::OCB-&gt;new("AES", $key, $nonce, $tag_len);
 $ae_dec-&gt;adata_add('additional_authenticated_data1');
 $ae_dec-&gt;adata_add('additional_authenticated_data2');
 my $pt = $ae_dec-&gt;decrypt_add('ciphertext1');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext2');
 $pt .= $ae_dec-&gt;decrypt_add('ciphertext3');
 $pt .= $ae_dec-&gt;decrypt_last('rest of data');
 $ae_dec-&gt;decrypt_done($expected_tag) or die "decrypt failed"; # constant-time tag check
 #or, if you need the computed tag, compare it with slow_eq from Crypt::Misc
 #(Perl's 'eq' is not constant-time and leaks timing information)
 my $computed_tag = $ae_dec-&gt;decrypt_done();
 die "decrypt failed" unless Crypt::Misc::slow_eq($computed_tag, $expected_tag);
 ### functional interface
 use Crypt::AuthEnc::OCB qw(ocb_encrypt_authenticate ocb_decrypt_verify);
 my $key = '...';
 my $nonce = '...';
 my $adata = '...';
 my $plaintext = '...';
 my $tag_len = 16;
 my ($ciphertext, $tag) = ocb_encrypt_authenticate('AES', $key, $nonce, $adata, $tag_len, $plaintext);
 my $decrypted = ocb_decrypt_verify('AES', $key, $nonce, $adata, $ciphertext, $tag);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements OCB v3 according to &lt;https://www.rfc-editor.org/rfc/rfc7253&gt;.</p>
<p>This is a stateful API. Build one message by calling, in order: &quot;new&quot;, optional &quot;adata_add&quot;, zero or more &quot;encrypt_add&quot; or &quot;decrypt_add&quot; calls for full blocks, one optional &quot;encrypt_last&quot; or &quot;decrypt_last&quot; for the final partial block, then &quot;encrypt_done&quot; or &quot;decrypt_done&quot;.</p>
<p>Use a fresh object per message. When verifying, decrypt_done($expected_tag) is the safer one-step form; decrypt_done() without arguments only returns the calculated tag. The first &quot;encrypt_done&quot; / &quot;decrypt_done&quot; call finalizes the object. After that, further &quot;adata_add&quot;, &quot;encrypt_add&quot;, &quot;encrypt_last&quot;, &quot;decrypt_add&quot;, &quot;decrypt_last&quot;, &quot;encrypt_done&quot;, and &quot;decrypt_done&quot; calls croak.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::AuthEnc::OCB qw(ocb_encrypt_authenticate ocb_decrypt_verify);
</pre> <h2>FUNCTIONS</h2> <h3>ocb_encrypt_authenticate</h3>
<pre> my ($ciphertext, $tag) = ocb_encrypt_authenticate($cipher, $key, $nonce, $adata, $tag_len, $plaintext);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] AES key of proper length (128/192/256 bits)
 # $nonce ... [binary string] unique nonce/salt (no need to keep it secret)
 # $adata ... [binary string] additional authenticated data
 # $tag_len . [integer] required length of output tag
</pre>
<p>Use tag lengths from 4 to 16 bytes. Out-of-range values passed to this functional helper are normalized to 16.</p> <h3>ocb_decrypt_verify</h3>
<pre>  my $plaintext = ocb_decrypt_verify($cipher, $key, $nonce, $adata, $ciphertext, $tag);
  # on error returns undef
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $ae is an existing AEAD object created via &quot;new&quot;, for example:</p>

<pre> my $ae = Crypt::AuthEnc::OCB-&gt;new($cipher, $key, $nonce);
</pre> <h3>new</h3>
<pre> my $ae = Crypt::AuthEnc::OCB-&gt;new($cipher, $key, $nonce, $tag_len);
 # $cipher .. [string] 'AES' or name of any other cipher with 16-byte block len
 # $key ..... [binary string] AES key of proper length (128/192/256 bits)
 # $nonce ... [binary string] unique nonce/salt (no need to keep it secret)
 # $tag_len . [integer] required length of output tag
</pre> <h3>adata_add</h3>
<p>Can be called only before the first &quot;encrypt_add&quot;, &quot;encrypt_last&quot;, &quot;decrypt_add&quot;, or &quot;decrypt_last&quot;. Returns the object itself (for chaining).</p>

<pre> $ae-&gt;adata_add($adata);                        #can be called multiple times
</pre> <h3>encrypt_add</h3>
<p>Returns a binary string of ciphertext (raw bytes).</p>

<pre> my $ciphertext = $ae-&gt;encrypt_add($data);      # can be called multiple times
 # note: \ must be a multiple of the block length (16 for AES)
</pre> <h3>encrypt_last</h3>
<pre> my $ciphertext = $ae-&gt;encrypt_last($data);
</pre> <h3>encrypt_done</h3>
<p>Returns the authentication tag as a binary string (raw bytes). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;encrypt_done();                 # returns $tag value
</pre> <h3>decrypt_add</h3>
<p>Returns a binary string of plaintext (raw bytes).</p>

<pre> my $plaintext = $ae-&gt;decrypt_add($ciphertext); # can be called multiple times
 # note: \ must be a multiple of the block length (16 for AES)
</pre> <h3>decrypt_last</h3>
<pre> my $plaintext = $ae-&gt;decrypt_last($data);
</pre> <h3>decrypt_done</h3>
<p>Without argument returns the computed tag as a binary string. With $tag argument returns 1 (success) or 0 (failure). This call finalizes the current message.</p>

<pre> my $tag = $ae-&gt;decrypt_done;           # returns $tag value
 #or
 my $result = $ae-&gt;decrypt_done($tag);  # returns 1 (success) or 0 (failure)
</pre> <h3>blocksize</h3>
<pre> my $bs = $ae-&gt;blocksize;   # always returns 16
</pre>
<p>Returns the block size of the underlying cipher (always 16, since OCB requires a 128-bit block cipher such as AES).</p> <h3>clone</h3>
<p>Returns a copy of the AEAD object in its current state.</p>

<pre> my $ae_new = $ae-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::AuthEnc::CCM, Crypt::AuthEnc::GCM, Crypt::AuthEnc::EAX</li> <li>&lt;https://en.wikipedia.org/wiki/OCB_mode&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7253&gt;</li>
</ul>

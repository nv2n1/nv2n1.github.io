---
title: "Crypt::Mode::CTR(3)"
name: "crypt-mode-ctr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mode-ctr/"
description: "Crypt::Mode::CTR – Block cipher mode CTR [Counter mode]"
---

<p>Crypt::Mode::CTR – Block cipher mode CTR [Counter mode]</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Mode::CTR;
   my $m = Crypt::Mode::CTR-&gt;new('AES');
   my $key = '1234567890123456';
   my $iv = '1234567890123456';
   my $plaintext = 'example plaintext';
   my $chunk1 = 'example ';
   my $chunk2 = 'plaintext';
   # encrypt or decrypt in one call
   my $single_ciphertext = $m-&gt;encrypt($plaintext, $key, $iv);
   my $single_plaintext = $m-&gt;decrypt($single_ciphertext, $key, $iv);
   # encrypt more chunks
   $m-&gt;start_encrypt($key, $iv);
   my $chunked_ciphertext = '';
   $chunked_ciphertext .= $m-&gt;add($chunk1);
   $chunked_ciphertext .= $m-&gt;add($chunk2);
   # decrypt more chunks
   $m-&gt;start_decrypt($key, $iv);
   my $chunked_plaintext = '';
   $chunked_plaintext .= $m-&gt;add($chunked_ciphertext);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CTR cipher mode. <b>Note:</b> It works only with ciphers from CryptX (Crypt::Cipher::NNNN).</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $m is an existing mode object created via &quot;new&quot;, for example:</p>

<pre> my $m = Crypt::Mode::CTR-&gt;new('AES');
</pre> <h3>new</h3>
<pre> my $m = Crypt::Mode::CTR-&gt;new($cipher_name);
 #or
 my $m = Crypt::Mode::CTR-&gt;new($cipher_name, $ctr_mode, $ctr_width);
 #or
 my $m = Crypt::Mode::CTR-&gt;new($cipher_name, $ctr_mode, $ctr_width, $cipher_rounds);
 # $cipher_name .. [string] one of 'AES', 'Anubis', 'Blowfish', 'CAST5', 'Camellia', 'DES', 'DES_EDE',
 #                 'KASUMI', 'Khazad', 'MULTI2', 'Noekeon', 'RC2', 'RC5', 'RC6',
 #                 'SAFERP', 'SAFER_K128', 'SAFER_K64', 'SAFER_SK128', 'SAFER_SK64',
 #                 'SEED', 'Skipjack', 'Twofish', 'XTEA', 'IDEA', 'Serpent'
 #                 or any &lt;NAME&gt; for which there is a Crypt::Cipher::&lt;NAME&gt; module
 # $ctr_mode ..... [integer] CTR_COUNTER_LITTLE_ENDIAN    (0) - little-endian counter (DEFAULT)
 #                 CTR_COUNTER_BIG_ENDIAN       (1) - big-endian counter
 #                 CTR_COUNTER_LITTLE_ENDIAN | 2 (2) - little-endian + RFC 3686 initial-counter-incrementing
 #                 CTR_COUNTER_BIG_ENDIAN | 2    (3) - big-endian + RFC 3686 initial-counter-incrementing
 # $ctr_width .... [integer] counter width in bytes (DEFAULT = full block width, e.g. 16 for AES)
 # $cipher_rounds ... [integer] optional, number of rounds for given cipher
</pre> <h3>encrypt</h3>
<p>Encrypts the plaintext in a single call. Returns the ciphertext as a binary string. The plaintext scalar is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre>   my $ciphertext = $m-&gt;encrypt($plaintext, $key, $iv);
</pre> <h3>decrypt</h3>
<p>Decrypts the ciphertext in a single call. Returns the plaintext as a binary string. The ciphertext scalar is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre>   my $plaintext = $m-&gt;decrypt($ciphertext, $key, $iv);
</pre> <h3>start_encrypt</h3>
<p>Initializes encryption mode. Returns the object itself.</p>

<pre>   $m-&gt;start_encrypt($key, $iv);
</pre> <h3>start_decrypt</h3>
<p>Initializes decryption mode. Returns the object itself.</p>

<pre>   $m-&gt;start_decrypt($key, $iv);
</pre> <h3>add</h3>
<p>Feeds data to the encryption or decryption stream. Returns a binary string.</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre>   # in encrypt mode
   my $ciphertext = $m-&gt;add($plaintext);
   # in decrypt mode
   my $plaintext = $m-&gt;add($ciphertext);
</pre> <h3>finish</h3>
<p>CTR is a streaming mode and does not use padding, so &quot;finish&quot; returns an empty string. It exists for API consistency with Crypt::Mode::CBC and Crypt::Mode::ECB and may be safely called or omitted.</p>

<pre>   $m-&gt;start_encrypt($key, $iv);
   my $ciphertext = '';
   $ciphertext .= $m-&gt;add($chunk1);
   $ciphertext .= $m-&gt;add($chunk2);
   $ciphertext .= $m-&gt;finish;   # returns ''
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::Cipher</li> <li>Crypt::Cipher::AES, Crypt::Cipher::Blowfish, ...</li> <li>&lt;https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation#Counter_.28CTR.29&gt;</li>
</ul>

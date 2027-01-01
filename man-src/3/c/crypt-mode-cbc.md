---
title: "Crypt::Mode::CBC(3)"
name: "crypt-mode-cbc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mode-cbc/"
description: "Crypt::Mode::CBC – Block cipher mode CBC [Cipher-block chaining]"
---

<p>Crypt::Mode::CBC – Block cipher mode CBC [Cipher-block chaining]</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Mode::CBC;
   my $m = Crypt::Mode::CBC-&gt;new('AES');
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
   $chunked_ciphertext .= $m-&gt;finish;
   # decrypt more chunks
   $m-&gt;start_decrypt($key, $iv);
   my $chunked_plaintext = '';
   $chunked_plaintext .= $m-&gt;add($chunked_ciphertext);
   $chunked_plaintext .= $m-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements CBC cipher mode. <b>Note:</b> It works only with ciphers from CryptX (Crypt::Cipher::NNNN).</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $m is an existing mode object created via &quot;new&quot;, for example:</p>

<pre> my $m = Crypt::Mode::CBC-&gt;new('AES');
</pre> <h3>new</h3>
<pre> my $m = Crypt::Mode::CBC-&gt;new($name);
 #or
 my $m = Crypt::Mode::CBC-&gt;new($name, $padding);
 #or
 my $m = Crypt::Mode::CBC-&gt;new($name, $padding, $cipher_rounds);
 # $name ....... [string] one of 'AES', 'Anubis', 'Blowfish', 'CAST5', 'Camellia', 'DES', 'DES_EDE',
 #               'KASUMI', 'Khazad', 'MULTI2', 'Noekeon', 'RC2', 'RC5', 'RC6',
 #               'SAFERP', 'SAFER_K128', 'SAFER_K64', 'SAFER_SK128', 'SAFER_SK64',
 #               'SEED', 'Skipjack', 'Twofish', 'XTEA', 'IDEA', 'Serpent'
 #               or any &lt;NAME&gt; for which there is a Crypt::Cipher::&lt;NAME&gt; module
 # $padding .... [integer] 0 no padding (plaintext size has to be multiple of block length)
 #               1 PKCS5 padding, Crypt::CBC's &quot;standard&quot; - DEFAULT
 #               2 Crypt::CBC's &quot;oneandzeroes&quot;
 #               3 ANSI X.923 padding
 #               4 zero padding
 #               5 zero padding (+a block of zeros if the output length is divisible by the blocksize)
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
<p>Finalizes the stream. In encryption mode, pads and encrypts the final block; in decryption mode, decrypts and removes padding from the final block. Returns the result as a binary string (may be empty if there is no data to flush).</p>

<pre>   # encrypt more chunks
   $m-&gt;start_encrypt($key, $iv);
   my $chunk1 = 'example ';
   my $chunk2 = 'plaintext';
   my $ciphertext = '';
   $ciphertext .= $m-&gt;add($chunk1);
   $ciphertext .= $m-&gt;add($chunk2);
   $ciphertext .= $m-&gt;finish;
   # decrypt more chunks
   $m-&gt;start_decrypt($key, $iv);
   my $plaintext = '';
   $plaintext .= $m-&gt;add($ciphertext);
   $plaintext .= $m-&gt;finish;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::Cipher</li> <li>Crypt::Cipher::AES, Crypt::Cipher::Blowfish, ...</li> <li>&lt;https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation#Cipher-block_chaining_.28CBC.29&gt;</li>
</ul>

---
title: "Crypt::Cipher(3)"
name: "crypt-cipher"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-cipher/"
description: "Crypt::Cipher – Generic interface to cipher functions"
---

<p>Crypt::Cipher – Generic interface to cipher functions</p> <h2>SYNOPSIS</h2>
<pre><code>   #### example 1 (encrypting single block)
   use Crypt::Cipher;
   my $key = '1234567890abcdef'; # 16 bytes, valid for AES-128
   my $plaintext_block = '1234567890123456'; # one AES block (16 bytes)
   my $c = Crypt::Cipher-&gt;new('AES', $key);
   my $blocksize  = $c-&gt;blocksize;
   my $ciphertext = $c-&gt;encrypt($plaintext_block);   # encrypt 1 block
   my $plaintext  = $c-&gt;decrypt($ciphertext);         #decrypt 1 block
   ### example 2 (using CBC mode)
   use Crypt::Mode::CBC;
   my $cbc_key = '1234567890abcdef'; # 16 bytes, valid for AES-128
   my $iv = 'fedcba0987654321';      # 16 bytes
   my $cbc = Crypt::Mode::CBC-&gt;new('AES');
   my $cbc_ciphertext = $cbc-&gt;encrypt("secret data", $cbc_key, $iv);
   #### example 3 (compatibility with Crypt::CBC)
   use Crypt::CBC;
   use Crypt::Cipher;
   my $compat_key = '1234567890abcdef'; # 16 bytes, valid for AES-128
   my $compat_iv = 'fedcba0987654321';  # 16 bytes
   my $cipher = Crypt::Cipher-&gt;new('AES', $compat_key);
   my $compat_cbc = Crypt::CBC-&gt;new( -cipher=&gt;$cipher, -iv=&gt;$compat_iv );
   my $compat_ciphertext = $compat_cbc-&gt;encrypt("secret data");</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to various symmetric cipher algorithms.</p>
<p><b>Note:</b> This module only implements single-block encryption and decryption. For general data, use a block mode such as Crypt::Mode::CBC, Crypt::Mode::CTR, or Crypt::CBC (which is slower).</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $c is an existing cipher object created via &quot;new&quot;, for example:</p>

<pre> my $c = Crypt::Cipher-&gt;new('AES', '1234567890abcdef');
</pre> <h3>new</h3>
<p>Constructor. Returns a reference to the cipher object.</p>

<pre> ## basic scenario
 my $c = Crypt::Cipher-&gt;new($name, $key);
 # $name = one of 'AES', 'Anubis', 'Blowfish', 'CAST5', 'Camellia', 'DES', 'DES_EDE',
 #                'KASUMI', 'Khazad', 'MULTI2', 'Noekeon', 'RC2', 'RC5', 'RC6',
 #                'SAFERP', 'SAFER_K128', 'SAFER_K64', 'SAFER_SK128', 'SAFER_SK64',
 #                'SEED', 'SM4', 'Skipjack', 'Twofish', 'XTEA', 'IDEA', 'Serpent'
 #                or any &lt;NAME&gt; for which there is a Crypt::Cipher::&lt;NAME&gt; module
 # $key = binary key (keysize should comply with selected cipher requirements)
 ## some of the ciphers (e.g. MULTI2, RC5, SAFER) allow one to set number of rounds
 my $c = Crypt::Cipher-&gt;new('MULTI2', $key, $rounds);
 # $rounds = positive integer (should comply with selected cipher requirements)
</pre> <h3>encrypt</h3>
<p>Encrypts $plaintext and returns $ciphertext. An empty string is accepted and returned unchanged; otherwise $plaintext must be exactly <b>blocksize</b> bytes long.</p>

<pre> my $ciphertext = $c-&gt;encrypt($plaintext);
</pre> <h3>decrypt</h3>
<p>Decrypts $ciphertext and returns $plaintext. An empty string is accepted and returned unchanged; otherwise $ciphertext must be exactly <b>blocksize</b> bytes long.</p>

<pre> my $plaintext = $c-&gt;decrypt($ciphertext);
</pre> <h3>keysize</h3>
<p>Just an alias for <b>max_keysize</b> (needed for Crypt::CBC compatibility).</p> <h3>max_keysize</h3>
<p>Returns the maximum allowed key size in bytes for the given cipher.</p>

<pre> $c-&gt;max_keysize;
 #or
 Crypt::Cipher-&gt;max_keysize('AES');
 #or
 Crypt::Cipher::max_keysize('AES');
</pre> <h3>min_keysize</h3>
<p>Returns the minimum allowed key size in bytes for the given cipher.</p>

<pre> $c-&gt;min_keysize;
 #or
 Crypt::Cipher-&gt;min_keysize('AES');
 #or
 Crypt::Cipher::min_keysize('AES');
</pre> <h3>blocksize</h3>
<p>Returns the block size in bytes for the given cipher.</p>

<pre> $c-&gt;blocksize;
 #or
 Crypt::Cipher-&gt;blocksize('AES');
 #or
 Crypt::Cipher::blocksize('AES');
</pre> <h3>default_rounds</h3>
<p>Returns the default number of rounds for the given cipher. Only some ciphers, such as MULTI2, RC5, and SAFER, let you set the number of rounds via new().</p>

<pre> $c-&gt;default_rounds;
 #or
 Crypt::Cipher-&gt;default_rounds('AES');
 #or
 Crypt::Cipher::default_rounds('AES');
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX</li> <li>See subclasses such as Crypt::Cipher::AES, Crypt::Cipher::Blowfish, ...</li>
</ul>

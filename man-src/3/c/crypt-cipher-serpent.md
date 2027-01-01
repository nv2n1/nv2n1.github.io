---
title: "Crypt::Cipher::Serpent(3)"
name: "crypt-cipher-serpent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-cipher-serpent/"
description: "Crypt::Cipher::Serpent – Symmetric cipher Serpent, key size: 128/192/256 bits"
---

<p>Crypt::Cipher::Serpent – Symmetric cipher Serpent, key size: 128/192/256 bits</p> <h2>SYNOPSIS</h2>
<pre><code>  ### example 1
  use Crypt::Mode::CBC;
  my $key = '...'; # length must be a valid key size for this cipher
  my $iv = '...';  # 16 bytes
  my $cbc = Crypt::Mode::CBC-&gt;new('Serpent');
  my $ciphertext = $cbc-&gt;encrypt("secret data", $key, $iv);
  ### example 2 (slower)
  use Crypt::CBC;
  use Crypt::Cipher::Serpent;
  my $key = '...'; # length must be a valid key size for this cipher
  my $iv = '...';  # 16 bytes
  my $cbc = Crypt::CBC-&gt;new( -cipher=&gt;'Cipher::Serpent', -key=&gt;$key, -iv=&gt;$iv );
  my $ciphertext = $cbc-&gt;encrypt("secret data");</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.055</i></p>
<p>This module implements the Serpent cipher. Its interface is compatible with Crypt::CBC.</p>
<p><b>Note:</b> This module only implements single-block encryption and decryption. For general data, use a block mode such as Crypt::Mode::CBC, Crypt::Mode::CTR, or Crypt::CBC (which is slower).</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $c is an existing cipher object created via &quot;new&quot;, for example:</p>

<pre> my $c = Crypt::Cipher::Serpent-&gt;new($key);
</pre> <h3>new</h3>
<pre> my $c = Crypt::Cipher::Serpent-&gt;new($key);
 #or
 my $c = Crypt::Cipher::Serpent-&gt;new($key, $rounds);
 # $key .... [binary string] key of an accepted length (see keysize, min_keysize, max_keysize)
 # $rounds . [integer] optional, number of rounds (if supported by the cipher; croaks on invalid value)
</pre> <h3>encrypt</h3>
<p>Encrypts exactly one block of plaintext. The length of $plaintext must equal &quot;blocksize&quot;; croaks otherwise. An empty string is accepted and returned unchanged.</p>

<pre> my $ciphertext = $c-&gt;encrypt($plaintext);
</pre>
<p>Returns the encrypted block as a binary string (raw bytes).</p> <h3>decrypt</h3>
<p>Decrypts exactly one block of ciphertext. The length of $ciphertext must equal &quot;blocksize&quot;; croaks otherwise. An empty string is accepted and returned unchanged.</p>

<pre> my $plaintext = $c-&gt;decrypt($ciphertext);
</pre>
<p>Returns the decrypted block as a binary string (raw bytes).</p> <h3>keysize</h3>
<p>Just an alias for &quot;max_keysize&quot;.</p>

<pre>  $c-&gt;keysize;
  #or
  Crypt::Cipher::Serpent-&gt;keysize;
  #or
  Crypt::Cipher::Serpent::keysize;
</pre> <h3>blocksize</h3>
<p>Returns the cipher block size (in bytes).</p>

<pre>  $c-&gt;blocksize;
  #or
  Crypt::Cipher::Serpent-&gt;blocksize;
  #or
  Crypt::Cipher::Serpent::blocksize;
</pre> <h3>max_keysize</h3>
<p>Returns the maximum key size (in bytes).</p>

<pre>  $c-&gt;max_keysize;
  #or
  Crypt::Cipher::Serpent-&gt;max_keysize;
  #or
  Crypt::Cipher::Serpent::max_keysize;
</pre> <h3>min_keysize</h3>
<p>Returns the minimum key size (in bytes).</p>

<pre>  $c-&gt;min_keysize;
  #or
  Crypt::Cipher::Serpent-&gt;min_keysize;
  #or
  Crypt::Cipher::Serpent::min_keysize;
</pre> <h3>default_rounds</h3>
<p>Returns the cipher's default round count.</p>

<pre>  $c-&gt;default_rounds;
  #or
  Crypt::Cipher::Serpent-&gt;default_rounds;
  #or
  Crypt::Cipher::Serpent::default_rounds;
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::Cipher</li> <li>&lt;https://en.wikipedia.org/wiki/Serpent_(cipher)&gt;</li>
</ul>

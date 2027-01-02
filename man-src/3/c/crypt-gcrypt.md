---
title: "Crypt::GCrypt(3)"
name: "crypt-gcrypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-gcrypt/"
description: "Crypt::GCrypt – Perl interface to the GNU Cryptographic library"
---

<p>Crypt::GCrypt – Perl interface to the GNU Cryptographic library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::GCrypt;
  
  my $cipher = Crypt::GCrypt-&gt;new(
    type =&gt; 'cipher',
    algorithm =&gt; 'aes', 
    mode =&gt; 'cbc'
  );
  $cipher-&gt;start('encrypting');
  
  $cipher-&gt;setkey('my secret key');
  $cipher-&gt;setiv('my init vector');
  my $ciphertext  = $cipher-&gt;encrypt('plaintext');
  $ciphertext .= $cipher-&gt;finish;
  my $plaintext  = $cipher-&gt;decrypt($ciphertext);
  $plaintext .= $cipher-&gt;finish;</code></pre><h2>ABSTRACT</h2>
<p>Crypt::GCrypt provides an object interface to the C libgcrypt library. It currently supports symmetric encryption/decryption and message digests, while asymmetric cryptography is being worked on.</p> <h2>BINDING INFO</h2> <h3><b>gcrypt_version()</b></h3>
<p>Returns a string indicating the running version of gcrypt.</p> <h3><b>built_against_version()</b></h3>
<p>Returns a string indicating the version of gcrypt that this module was built against. This is likely only to be useful in a debugging situation.</p> <h2>SYMMETRIC CRYPTOGRAPHY</h2> <h3><b>cipher_algo_available()</b></h3>
<p>Determines whether a given cipher algorithm is available in the local gcrypt installation:</p>

<pre>  if (Crypt::GCrypt::cipher_algo_available('aes')) {
    # do stuff with aes
  }
</pre> <h3><b>new()</b></h3>
<p>In order to encrypt/decrypt your data using a symmetric cipher you first have to build a Crypt::GCrypt object:</p>

<pre>  my $cipher = Crypt::GCrypt-&gt;new(
    type =&gt; 'cipher',
    algorithm =&gt; 'aes', 
    mode =&gt; 'cbc'
  );
</pre>
<p>The <i>type</i> argument must be &quot;cipher&quot; and <i>algorithm</i> is required too. See below for a description of available algorithms and other initialization parameters:</p>
<dl> 
<dt>algorithm</dt> 
<dd>This may be one of the following:</dd>
</dl> <dl> 
<dt><b>3des</b></dt> 
<dd>Triple-DES with 3 Keys as EDE. The key size of this algorithm is 168 but you have to pass 192 bits because the most significant bits of each byte are ignored.</dd> 
<dt><b>aes</b></dt> 
<dd>AES (Rijndael) with a 128 bit key.</dd> 
<dt><b>aes192</b></dt> 
<dd>AES (Rijndael) with a 192 bit key.</dd> 
<dt><b>aes256</b></dt> 
<dd>AES (Rijndael) with a 256 bit key.</dd> 
<dt><b>blowfish</b></dt> 
<dd>The blowfish algorithm. The current implementation allows only for a key size of 128 bits (and thus is not compatible with Crypt::Blowfish).</dd> 
<dt><b>cast5</b></dt> 
<dd>CAST128-5 block cipher algorithm. The key size is 128 bits.</dd> 
<dt><b>des</b></dt> 
<dd>Standard DES with a 56 bit key. You need to pass 64 bit but the high bits of each byte are ignored. Note, that this is a weak algorithm which can be broken in reasonable time using a brute force approach.</dd> 
<dt><b>twofish</b></dt> 
<dd>The Twofish algorithm with a 256 bit key.</dd> 
<dt><b>twofish128</b></dt> 
<dd>The Twofish algorithm with a 128 bit key.</dd> 
<dt><b>arcfour</b></dt> 
<dd>An algorithm which is 100% compatible with RSA Inc.'s RC4 algorithm. Note that this is a stream cipher and must be used very carefully to avoid a couple of weaknesses.</dd>
</dl> 
<dl> 
<dt>mode</dt> 
<dd>This is a string specifying one of the following encryption/decryption modes:</dd>
</dl> <dl> 
<dt><b>stream</b></dt> 
<dd>only available for stream ciphers</dd> 
<dt><b>ecb</b></dt> 
<dd>doesn't use an IV, encrypts each block independently</dd> 
<dt><b>cbc</b></dt> 
<dd>the current ciphertext block is encryption of current plaintext block xor-ed with last ciphertext block</dd> 
<dt><b>cfb</b></dt> 
<dd>the current ciphertext block is the current plaintext block xor-ed with the current keystream block, which is the encryption of the last ciphertext block</dd> 
<dt><b>ofb</b></dt> 
<dd>the current ciphertext block is the current plaintext block xor-ed with the current keystream block, which is the encryption of the last keystream block</dd>
</dl> <p>If no mode is specified then <b>cbc</b> is selected for block ciphers, and <b>stream</b> for stream ciphers.</p> <dl> 
<dt>padding</dt> 
<dd>When the last block of plaintext is shorter than the block size, it must be padded before encryption. Padding should permit a safe unpadding after decryption. Crypt::GCrypt currently supports two methods:</dd>
</dl> <dl> 
<dt><b>standard</b></dt> 
<dd>This is also known as PKCS#5 padding, as it's binary safe. The string is padded with the number of bytes that should be truncated. It's compatible with Crypt::CBC.</dd> 
<dt><b>null</b></dt> 
<dd>Only for text strings. The block will be padded with null bytes (00). If the last block is a full block and blocksize is 8, a block of &quot;0000000000000000&quot; will be appended.</dd> 
<dt><b>none</b></dt> 
<dd>By setting the padding method to &quot;none&quot;, Crypt::GCrypt will only accept a multiple of blklen as input for &quot;<b>encrypt()</b>&quot;.</dd>
</dl> 
<dl> 
<dt>secure</dt> 
<dd>If this option is set to a true value, all data associated with this cipher will be put into non-swappable storage, if possible.</dd> 
<dt>enable_sync</dt> 
<dd>Enable the CFB sync operation.</dd>
</dl>
<p>Once you've got your cipher object the following methods are available:</p> <h3><b>start()</b></h3>
<pre>   $cipher-&gt;start('encrypting');
   $cipher-&gt;start('decrypting');
</pre>
<p>This method must be called before any call to <b>setkey()</b> or <b>setiv()</b>. It prepares the cipher for encryption or decryption, resetting the internal state.</p> <h3><b>setkey()</b></h3>
<pre>   $cipher-&gt;setkey('my secret key');
</pre>
<p>Encryption and decryption operations will use this key until a different one is set. If your key is shorter than the cipher's keylen (see the &quot;keylen&quot; method) it will be zero-padded, if it is longer it will be truncated.</p> <h3><b>setiv()</b></h3>
<pre>   $cipher-&gt;setiv('my iv');
</pre>
<p>Set the initialisation vector for the next encrypt/decrypt operation. If <i>IV</i> is missing a &quot;standard&quot; IV of all zero is used. The same IV is set in newly created cipher objects.</p> <h3><b>encrypt()</b></h3>
<pre>   $ciphertext = $cipher-&gt;encrypt($plaintext);
</pre>
<p>This method encrypts <i>$plaintext</i><i></i> with <i></i><i>$cipher</i><i></i>, returning the corresponding ciphertext. The output is buffered; this means that you'll only get multiples of $cipher's block size and that at the end you'll have to call &quot;<b>finish()</b>&quot;.</p> <h3><b>finish()</b></h3>
<pre>    $ciphertext .= $cipher-&gt;finish;
    
    $plaintext .= $cipher-&gt;finish;
</pre>
<p>The CBC algorithm must buffer data blocks internally until there are even multiples of the encryption algorithm's blocksize (typically 8 or 16 bytes). After the last call to <b>encrypt()</b> or <b>decrypt()</b> you should call <b>finish()</b> to flush the internal buffer and return any leftover data. This method will also take care of padding/unpadding of data (see the &quot;padding&quot; option above).</p> <h3><b>decrypt()</b></h3>
<pre>   $plaintext = $cipher-&gt;decrypt($ciphertext);
</pre>
<p>The counterpart to encrypt, decrypt takes a <i>$ciphertext</i><i></i> and produces the original plaintext (given that the right key was used, of course). The output is buffered; this means that you'll only get multiples of $cipher's block size and that at the end you'll have to call &quot;<b>finish()</b>&quot;.</p> <h3><b>keylen()</b></h3>
<pre>   print &quot;Key length is &quot; . $cipher-&gt;keylen();
</pre>
<p>Returns the number of bytes of keying material this cipher needs.</p> <h3><b>blklen()</b></h3>
<pre>   print &quot;Block size is &quot; . $cipher-&gt;blklen();
</pre>
<p>As their name implies, block ciphers operate on blocks of data. This method returns the size of this blocks in bytes for this particular cipher. For stream ciphers 1 is returned, since this implementation does not feed less than a byte into the cipher.</p> <h3><b>sync()</b></h3>
<pre>   $cipher-&gt;sync();
</pre>
<p>Apply the CFB sync operation.</p> <h2>MESSAGE DIGESTS</h2> <h3><b>digest_algo_available()</b></h3>
<p>Determines whether a given digest algorithm is available in the local gcrypt installation:</p>

<pre>   if (Crypt::GCrypt::digest_algo_available('sha256')) {
      # do stuff with sha256
   }
</pre> <h3><b>new()</b></h3>
<p>In order to create a message digest, you first have to build a Crypt::GCrypt object:</p>

<pre>  my $digest = Crypt::GCrypt-&gt;new(
    type =&gt; 'digest',
    algorithm =&gt; 'sha256',
  );
</pre>
<p>The <i>type</i> argument must be &quot;digest&quot; and <i>algorithm</i> is required too. See below for a description of available algorithms and other initialization parameters:</p>
<dl> 
<dt>algorithm</dt> 
<dd>Depending on your available version of gcrypt, this can be one of the following hash algorithms. Note that some gcrypt installations do not implement certain algorithms (see <b>digest_algo_available()</b>).</dd>
</dl> <dl> 
<dt><b>md4</b></dt> 
 
<dt><b>md5</b></dt> 
 
<dt><b>ripemd160</b></dt> 
 
<dt><b>sha1</b></dt> 
 
<dt><b>sha224</b></dt> 
 
<dt><b>sha256</b></dt> 
 
<dt><b>sha384</b></dt> 
 
<dt><b>sha512</b></dt> 
 
<dt><b>tiger192</b></dt> 
 
<dt><b>whirlpool</b></dt> 

</dl> 
<dl> 
<dt>secure</dt> 
<dd>If this option is set to a true value, all data associated with this digest will be put into non-swappable storage, if possible.</dd> 
<dt>hmac</dt> 
<dd>If the digest is expected to be used as a keyed-Hash Message Authentication Code (HMAC), supply the key with this argument. It is good practice to ensure that the key is at least as long as the digest used.</dd>
</dl>
<p>Once you've got your digest object the following methods are available:</p> <h3><b>digest_length()</b></h3>
<pre>    my $len = $digest-&gt;digest_length();
</pre>
<p>Returns the length in bytes of the digest produced by this algorithm.</p> <h3><b>write()</b></h3>
<pre>    $digest-&gt;write($data);
</pre>
<p>Feeds data into the hash context. Once you have called <b>read()</b>, this method can't be called anymore.</p> <h3><b>reset()</b></h3>
<p>Re-initializes the digest with the same parameters it was initially created with. This allows <b>write()</b>ing again, after a call to <b>read()</b>.</p> <h3><b>clone()</b></h3>
<p>Creates a new digest object with the exact same internal state. This is useful if you want to retrieve intermediate digests (i.e. <b>read()</b> from the copy and continue <b>write()</b>ing to the original).</p> <h3><b>read()</b></h3>
<pre>    my $md = $digest-&gt;read();
</pre>
<p>Completes the digest and return the resultant string. You can call this multiple times, and it will return the same information. Once a digest object has been <b>read()</b>, it may not be written to.</p> <h2>THREAD SAFETY</h2>
<p>libgcrypt is initialized with support for Pthread, so this module should be thread safe.</p> <h2>SEE ALSO</h2>
<p>Crypt::GCrypt::MPI supports Multi-precision integers (bignum math) using libgcrypt as the backend implementation.</p> <h2>BUGS AND FEEDBACK</h2>
<p>There are no known bugs. You are very welcome to write mail to the author (aar@cpan.org) with your contributions, comments, suggestions, bug reports or complaints.</p> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p>Alessandro Ranellucci &lt;aar@cpan.org&gt;</p>
<p>Daniel Kahn Gillmor (message digests) &lt;dkg@fifthhorseman.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) Alessandro Ranellucci. Crypt::GCrypt is free software, you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was initially inspired by the GCrypt.pm bindings made by Robert Bihlmeyer in 2002. Thanks to users who give feedback and submit patches (see Changelog).</p> <h2>DISCLAIMER</h2>
<p>This software is provided by the copyright holders and contributors ``as is'' and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. In no event shall the regents or contributors be liable for any direct, indirect, incidental, special, exemplary, or consequential damages (including, but not limited to, procurement of substitute goods or services; loss of use, data, or profits; or business interruption) however caused and on any theory of liability, whether in contract, strict liability, or tort (including negligence or otherwise) arising in any way out of the use of this software, even if advised of the possibility of such damage.</p>

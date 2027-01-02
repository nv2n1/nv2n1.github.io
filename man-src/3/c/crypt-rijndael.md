---
title: "Crypt::Rijndael(3)"
name: "crypt-rijndael"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-rijndael/"
description: "Crypt::Rijndael – Crypt::CBC compliant Rijndael encryption module"
---

<p>Crypt::Rijndael – Crypt::CBC compliant Rijndael encryption module</p> <h2>VERSION</h2>
<p>Version 1.16</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::Rijndael;
 # keysize() is 32, but 24 and 16 are also possible
 # blocksize() is 16
 $cipher = Crypt::Rijndael-&gt;new( "a" x 32, Crypt::Rijndael::MODE_CBC() );
 $cipher-&gt;set_iv($iv);
 $crypted = $cipher-&gt;encrypt($plaintext);
        # - OR -
 $plaintext = $cipher-&gt;decrypt($crypted);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Rijndael cipher, which has just been selected as the Advanced Encryption Standard.</p>
<dl> 
<dt>keysize</dt> 
<dd>Returns the keysize, which is 32 (bytes). The Rijndael cipher actually supports keylengths of 16, 24 or 32 bytes, but there is no way to communicate this to &quot;Crypt::CBC&quot;.</dd> 
<dt>blocksize</dt> 
<dd>The blocksize for Rijndael is 16 bytes (128 bits), although the algorithm actually supports any blocksize that is any multiple of our bytes. 128 bits, is however, the AES-specified block size, so this is all we support.</dd> 
<dt>$cipher = Crypt::Rijndael-&gt;new( $key [, $mode] )</dt> 
<dd>Create a new &quot;Crypt::Rijndael&quot; cipher object with the given key (which must be 128, 192 or 256 bits long). The additional $mode argument is the encryption mode, either &quot;MODE_ECB&quot; (electronic codebook mode, the default), &quot;MODE_CBC&quot; (cipher block chaining, the same that &quot;Crypt::CBC&quot; does), &quot;MODE_CFB&quot; (128-bit cipher feedback), &quot;MODE_OFB&quot; (128-bit output feedback), or &quot;MODE_CTR&quot; (counter mode). <p>ECB mode is very insecure (read a book on cryptography if you don't know why!), so you should probably use CBC mode.</p> </dd> 
<dt>$cipher-&gt;set_iv($iv)</dt> 
<dd>This allows you to change the initial value vector used by the chaining modes. It is not relevant for ECB mode.</dd> 
<dt>$cipher-&gt;encrypt($data)</dt> 
<dd>Encrypt data. The size of $data must be a multiple of &quot;blocksize&quot; (16 bytes), otherwise this function will croak. Apart from that, it can be of (almost) any length.</dd> 
<dt>$cipher-&gt;decrypt($data)</dt> 
<dd>Decrypts $data.</dd>
</dl> <h3>Encryption modes</h3>
<p>Use these constants to select the cipher type:</p>
<dl> 
<dt>MODE_CBC - Cipher Block Chaining</dt> 
 
<dt>MODE_CFB - Cipher feedback</dt> 
 
<dt>MODE_CTR - Counter mode</dt> 
 
<dt>MODE_ECB - Electronic cookbook mode</dt> 
 
<dt>MODE_OFB - Output feedback</dt> 
 
<dt>MODE_PCBC - ignore this one for now :)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Crypt::CBC, http://www.csrc.nist.gov/encryption/aes/</p> <h2>BUGS</h2>
<p>Should EXPORT or EXPORT_OK the MODE constants.</p> <h2>AUTHOR</h2>
<p>Currently maintained by Leon Timmermans &quot;leont@cpan.org&quot;.</p>
<p>Previously maintained by brian d foy, &quot;&lt;bdfoy@cpan.org&gt;&quot;.</p>
<p>Original code by Rafael R. Sevilla.</p>
<p>The Rijndael Algorithm was developed by Vincent Rijmen and Joan Daemen, and has been selected as the US Government's Advanced Encryption Standard.</p> <h2>SOURCE</h2>
<p>This code is in Github:</p>

<pre>        git://github.com/leont/crypt-rijndael.git
</pre> <h2>LICENSE</h2>
<p>This software is licensed under the Lesser GNU Public License v3 (29 June 2007). See the included COPYING file for details.</p>

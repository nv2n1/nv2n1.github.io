---
title: "Crypt::Blowfish(3)"
name: "crypt-blowfish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-blowfish/"
description: "Crypt::Blowfish – Perl Blowfish encryption module"
---

<p>Crypt::Blowfish – Perl Blowfish encryption module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::Blowfish;
  my $cipher = new Crypt::Blowfish $key; 
  my $ciphertext = $cipher-&gt;encrypt($plaintext);
  my $plaintext  = $cipher-&gt;decrypt($ciphertext);
  You probably want to use this in conjunction with 
  a block chaining module like Crypt::CBC.</code></pre><h2>DESCRIPTION</h2>
<p>Blowfish is capable of strong encryption and can use key sizes up to 56 bytes (a 448 bit key). You're encouraged to take advantage of the full key size to ensure the strongest encryption possible from this module.</p>
<p>Crypt::Blowfish has the following methods:</p>

<pre> blocksize()
 keysize()
 encrypt()
 decrypt()
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>blocksize</dt> 
<dd>Returns the size (in bytes) of the block cipher. <p>Crypt::Blowfish doesn't return a key size due to its ability to use variable-length keys. More accurately, it shouldn't, but it does anyway to play nicely with others.</p> </dd> 
<dt>new</dt> 
<dd> <pre>        my $cipher = new Crypt::Blowfish $key;
    </pre> <p>This creates a new Crypt::Blowfish BlockCipher object, using $key, where $key is a key of keysize() bytes (minimum of eight bytes).</p> </dd> 
<dt>encrypt</dt> 
<dd> <pre>        my $cipher = new Crypt::Blowfish $key;
        my $ciphertext = $cipher-&gt;encrypt($plaintext);
    </pre> <p>This function encrypts $plaintext and returns the $ciphertext where $plaintext and $ciphertext must be of blocksize() bytes. (hint: Blowfish is an 8 byte block cipher)</p> </dd> 
<dt>decrypt</dt> 
<dd> <pre>        my $cipher = new Crypt::Blowfish $key;
        my $plaintext = $cipher-&gt;decrypt($ciphertext);
    </pre> <p>This function decrypts $ciphertext and returns the $plaintext where $plaintext and $ciphertext must be of blocksize() bytes. (hint: see previous hint)</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>        my $key = pack(&quot;H16&quot;, &quot;0123456789ABCDEF&quot;);  # min. 8 bytes
        my $cipher = new Crypt::Blowfish $key;
        my $ciphertext = $cipher-&gt;encrypt(&quot;plaintex&quot;);  # SEE NOTES 
        print unpack(&quot;H16&quot;, $ciphertext), &quot;\n&quot;;
</pre> <h2>PLATFORMS</h2>
<pre>        Please see the README document for platforms and performance
        tests.
</pre> <h2>NOTES</h2>
<p>The module is capable of being used with Crypt::CBC. You're encouraged to read the perldoc for Crypt::CBC if you intend to use this module for Cipher Block Chaining modes. In fact, if you have any intentions of encrypting more than eight bytes of data with this, or any other block cipher, you're going to need <b>some</b> type of block chaining help. Crypt::CBC tends to be very good at this. If you're not going to encrypt more than eight bytes, your data <b>must</b> be <b>exactly</b> eight bytes long. If need be, do your own padding. &quot;\0&quot; as a null byte is perfectly valid to use for this.</p> <h2>SEE ALSO</h2>
<p>Crypt::CBC, Crypt::DES, Crypt::IDEA</p>
<p>Bruce Schneier, <i>Applied Cryptography</i>, 1995, Second Edition, published by John Wiley &amp; Sons, Inc.</p> <h2>COPYRIGHT</h2>
<p>The implementation of the Blowfish algorithm was developed by, and is copyright of, A.M. Kuchling.</p>
<p>Other parts of the perl extension and module are copyright of Systemics Ltd ( http://www.systemics.com/ ).</p>
<p>Code revisions, updates, and standalone release are copyright 1999-2010 W3Works, LLC.</p> <h2>AUTHOR</h2>
<p>Original algorithm, Bruce Shneier. Original implementation, A.M. Kuchling. Original Perl implementation, Systemics Ltd. Current maintenance by W3Works, LLC.</p>
<p>Current revision and maintainer: Dave Paris &lt;amused@pobox.com&gt;</p>

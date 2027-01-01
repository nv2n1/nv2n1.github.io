---
title: "Crypt::DES(3)"
name: "crypt-des"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-des/"
description: "Crypt::DES – Perl DES encryption module"
---

<p>Crypt::DES – Perl DES encryption module</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::DES;
        my $key = pack("H16", "0123456789ABCDEF");
        my $cipher = Crypt::DES-&gt;new($key);
        my $ciphertext = $cipher-&gt;encrypt($plaintext);
        my $plaintext = $cipher-&gt;decrypt($ciphertext);</code></pre><h2>DESCRIPTION</h2>
<p>The module implements the Crypt::CBC interface, which has the following methods</p>
<dl> 
<dt>blocksize</dt> 
 
<dt>keysize</dt> 
 
<dt>encrypt</dt> 
 
<dt>decrypt</dt> 

</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>blocksize</dt> 
<dd>Returns the size (in bytes) of the block cipher.</dd> 
<dt>keysize</dt> 
<dd>Returns the size (in bytes) of the key. Optimal size is 8 bytes.</dd> 
<dt>new</dt> 
<dd> <pre>        my $cipher = Crypt::DES-&gt;new($key);
    </pre> <p>This creates a new Crypt::DES BlockCipher object, using $key, where $key is a key of keysize() bytes.</p> </dd> 
<dt>encrypt</dt> 
<dd> <pre>        my $cipher = Crypt::DES-&gt;new($key);
        my $ciphertext = $cipher-&gt;encrypt($plaintext);
    </pre> <p>This function encrypts $plaintext and returns the $ciphertext where $plaintext and $ciphertext should be of blocksize() bytes.</p> </dd> 
<dt>decrypt</dt> 
<dd> <pre>        my $cipher = Crypt::DES-&gt;new($key);
        my $plaintext = $cipher-&gt;decrypt($ciphertext);
    </pre> <p>This function decrypts $ciphertext and returns the $plaintext where $plaintext and $ciphertext should be of blocksize() bytes.</p> </dd>
</dl> <h2>Security Considerations</h2>
<p>This module is not deprecated as there may still be a reason to encrypt and decrypt using DES. However, DES is known to be weak. In 2026 a standard laptop can brute-force a DES key in a few days. <b>DO NOT use DES (or this module) with any expectation of</b> <b>security</b>.</p> <h2>EXAMPLE</h2>
<pre>        my $key = pack(&quot;H16&quot;, &quot;0123456789ABCDEF&quot;);
        my $cipher = Crypt::DES-&gt;new($key);
        my $ciphertext = $cipher-&gt;encrypt(&quot;plaintex&quot;);  # NB - 8 bytes
        print unpack(&quot;H16&quot;, $ciphertext), &quot;\n&quot;;
        my $plaintext = $cipher-&gt;decrypt($ciphertext);
        print $plaintext, &quot;\n&quot;;
</pre> <h2>NOTES</h2>
<p>Do note that DES only uses 8 byte keys and only works on 8 byte data blocks. If you're intending to encrypt larger blocks or entire files, please use Crypt::CBC in conjunction with this module. See the Crypt::CBC documentation for proper syntax and use.</p>
<p>Also note that the DES algorithm is, by today's standard, weak encryption. CryptX (Crypt::Cipher::AES) is recommended if you want to replace Crypt::DES in a Crypt::CBC use case. Otherwise, replacing it with something like Crypt::AuthEnc::GCM would be recommended.</p> <h2>SEE ALSO</h2>
<p>Crypt::AuthEnc::GCM Crypt::Blowfish Crypt::IDEA</p>
<p>Bruce Schneier, <i>Applied Cryptography</i>, 1995, Second Edition, published by John Wiley &amp; Sons, Inc.</p> <h2>COPYRIGHT</h2>
<p>The implementation of the DES algorithm was developed by, and is copyright of, Eric Young (eay@mincom.oz.au). Other parts of the perl extension and module are copyright of Systemics Ltd ( http://www.systemics.com/ ). Cross-platform work and packaging for single algorithm distribution is copyright of W3Works, LLC.</p> <h2>MAINTAINER</h2>
<p>This single-algorithm package and cross-platform code is maintained by Dave Paris &lt;amused@pobox.com&gt;.</p>
<p>Timothy Legge &lt;timlegge@gmail.com&gt; started maintaining this module as of version 2.08.</p>

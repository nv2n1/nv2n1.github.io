---
title: "Crypt::CAST5(3)"
name: "crypt-cast5"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-cast5/"
description: "Crypt::CAST5 – CAST5 block cipher"
---

<p>Crypt::CAST5 – CAST5 block cipher</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::CBC;
    my $crypt = Crypt::CBC-&gt;new({
        key    =&gt; "secret key",
        cipher =&gt; "CAST5",
    });
    my $message = "All mimsy were the borogoves";
    my $ciphertext = $crypt-&gt;encrypt($message);
    print unpack("H*", $ciphertext), "\n";
    my $plaintext = $crypt-&gt;decrypt($ciphertext);
    print $plaintext, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an implementation of the CAST5 block cipher using compiled C code for increased speed. CAST5 is also known as CAST-128. It is a product of the CAST design procedure developed by C. Adams and S. Tavares.</p>
<p>The CAST5 cipher is available royalty-free.</p> <h2>FUNCTIONS</h2> <h3>blocksize</h3>
<p>Returns the CAST5 block size, which is 8 bytes. This function exists so that Crypt::CAST5 can work with Crypt::CBC.</p> <h3>keysize</h3>
<p>Returns the maximum CAST5 key size, 16 bytes.</p> <h3>new</h3>
<pre>    $cast5 = Crypt::CAST5-&gt;new($key);
</pre>
<p>Create a new encryption object. If the optional key parameter is given, it will be passed to the <b>init()</b> function.</p> <h3>init</h3>
<pre>    $cast5-&gt;init($key);
</pre>
<p>Set or change the encryption key to be used. The key must be from 40 bits (5 bytes) to 128 bits (16 bytes) in length. Note that if the key used is 80 bits or less, encryption and decryption will be somewhat faster.</p>
<p>It is best for the key to be random binary data, not something printable like a password. A message digest function may be useful for converting a password to an encryption key; see Digest::SHA1 or Digest::MD5. Note that Crypt::CBC runs the given &quot;key&quot; through MD5 to get the actual encryption key.</p> <h3>encrypt</h3>
<pre>    $ciphertext = $cast5-&gt;encrypt($plaintext);
</pre>
<p>Encrypt a block of plaintext using the current encryption key, and return the corresponding ciphertext. The input must be 8 bytes long, and the output has the same length. Note that the encryption is in ECB mode, which means that it encrypts each block independently. That can leave you vulnerable to dictionary attacks, so it is generally best to use some form of chaining between blocks; see Crypt::CBC.</p> <h3>decrypt</h3>
<pre>    $plaintext = $cast5-&gt;decrypt($ciphertext);
</pre>
<p>Decrypt the ciphertext and return the corresponding plaintext.</p> <h2>SEE ALSO</h2>
<p>RFC 2144, &quot;The CAST-128 Encryption Algorithm&quot;, C. Adams, May 1997</p>
<p>Crypt::CBC</p> <h2>AUTHOR</h2>
<p>Bob Mathews, &lt;bobmathews@alumni.calpoly.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2002-2006 Bob Mathews</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "File::KDBX::Cipher::Stream(3)"
name: "file-kdbx-cipher-stream"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-cipher-stream/"
description: "File::KDBX::Cipher::Stream – A cipher stream encrypter/decrypter"
---

<p>File::KDBX::Cipher::Stream – A cipher stream encrypter/decrypter</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Cipher::Stream;
    my $cipher = File::KDBX::Cipher::Stream-&gt;new(algorithm =&gt; $algorithm, key =&gt; $key, iv =&gt; $iv);</code></pre><h2>DESCRIPTION</h2>
<p>A subclass of File::KDBX::Cipher for encrypting and decrypting data using a stream cipher.</p> <h2>ATTRIBUTES</h2> <h3>counter</h3>
<pre>    $counter = $cipher-&gt;counter;
</pre>
<p>Get the initial counter / block count into the keystream.</p> <h3>offset</h3>
<pre>    $offset = $cipher-&gt;offset;
</pre>
<p>Get the initial byte offset into the keystream. This has precedence over &quot;counter&quot; if both are set.</p> <h2>METHODS</h2> <h3>crypt</h3>
<pre>    $ciphertext = $cipher-&gt;crypt($plaintext);
    $plaintext = $cipher-&gt;crypt($ciphertext);
</pre>
<p>Encrypt or decrypt some data. These ciphers are symmetric, so encryption and decryption are the same operation. This method is an alias for both &quot;encrypt&quot; in File::KDBX::Cipher and &quot;decrypt&quot; in File::KDBX::Cipher.</p> <h3>keystream</h3>
<pre>    $stream = $cipher-&gt;keystream;
</pre>
<p>Access the keystream.</p> <h3>dup</h3>
<pre>    $cipher_copy = $cipher-&gt;dup(%attributes);
</pre>
<p>Get a copy of an existing cipher with the counter reset, optionally applying new attributes.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

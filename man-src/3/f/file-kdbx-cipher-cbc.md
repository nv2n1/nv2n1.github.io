---
title: "File::KDBX::Cipher::CBC(3)"
name: "file-kdbx-cipher-cbc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-cipher-cbc/"
description: "File::KDBX::Cipher::CBC – A CBC block cipher mode encrypter/decrypter"
---

<p>File::KDBX::Cipher::CBC – A CBC block cipher mode encrypter/decrypter</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Cipher::CBC;
    my $cipher = File::KDBX::Cipher::CBC-&gt;new(algorithm =&gt; $algo, key =&gt; $key, iv =&gt; $iv);</code></pre><h2>DESCRIPTION</h2>
<p>A subclass of File::KDBX::Cipher for encrypting and decrypting data using the CBC block cipher mode.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

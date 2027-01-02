---
title: "File::KDBX::KDF::AES(3)"
name: "file-kdbx-kdf-aes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-kdf-aes/"
description: "File::KDBX::KDF::AES – Using the AES cipher as a key derivation function"
---

<p>File::KDBX::KDF::AES – Using the AES cipher as a key derivation function</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>An AES-256-based key derivation function. This is a File::KDBX::KDF subclass.</p>
<p>This KDF has a long, solid track record. It is supported in both KDBX3 and KDBX4.</p> <h2>ATTRIBUTES</h2> <h3>rounds</h3>
<pre>    $rounds = $kdf-&gt;rounds;
</pre>
<p>Get the number of times to run the function during transformation.</p> <h2>CAVEATS</h2>
<p>This module can be pretty slow when the number of rounds is high. If you have File::KDBX::XS, that will help. If your perl has &quot;fork&quot;, that will also help. If you need to turn off one or both of these optimizations for some reason, set the &quot;PERL_ONLY&quot; (to prevent Loading &quot;File::KDBX::XS&quot;) and &quot;NO_FORK&quot; environment variables.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

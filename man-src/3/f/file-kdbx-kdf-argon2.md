---
title: "File::KDBX::KDF::Argon2(3)"
name: "file-kdbx-kdf-argon2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-kdf-argon2/"
description: "File::KDBX::KDF::Argon2 – The Argon2 family of key derivation functions"
---

<p>File::KDBX::KDF::Argon2 – The Argon2 family of key derivation functions</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>An Argon2 key derivation function. This is a File::KDBX::KDF subclass.</p>
<p>This KDF allows for excellent resistance to ASIC password cracking. It's a solid choice but doesn't have the track record of File::KDBX::KDF::AES and requires using the KDBX4+ file format.</p> <h2>ATTRIBUTES</h2> <h3>salt</h3> <h3>parallelism</h3> <h3>memory</h3> <h3>iterations</h3> <h3>version</h3> <h3>secret</h3> <h3>assocdata</h3>
<p>Get various KDF parameters.</p>
<p>&quot;version&quot;, &quot;secret&quot; and &quot;assocdata&quot; are currently unused.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

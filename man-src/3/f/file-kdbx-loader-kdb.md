---
title: "File::KDBX::Loader::KDB(3)"
name: "file-kdbx-loader-kdb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-loader-kdb/"
description: "File::KDBX::Loader::KDB – Read KDB files"
---

<p>File::KDBX::Loader::KDB – Read KDB files</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>Read older KDB (KeePass 1) files. This feature requires an additional module to be installed:</p>
<dl> 
<dt>•</dt> 
<dd>File::KeePass</dd>
</dl> <h2>FUNCTIONS</h2> <h3>convert_keepass_to_kdbx</h3>
<pre>    $kdbx = convert_keepass_to_kdbx($keepass);
    $kdbx = convert_keepass_to_kdbx($keepass, $kdbx);
</pre>
<p>Convert a File::KeePass to a File::KDBX.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

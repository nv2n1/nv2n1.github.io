---
title: "File::KDBX::Dumper::Raw(3)"
name: "file-kdbx-dumper-raw"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-dumper-raw/"
description: "File::KDBX::Dumper::Raw – A no-op dumper that dumps content as-is"
---

<p>File::KDBX::Dumper::Raw – A no-op dumper that dumps content as-is</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Dumper;
    use File::KDBX;
    my $kdbx = File::KDBX-&gt;new;
    $kdbx-&gt;raw("Secret file contents\n");
    $kdbx-&gt;dump_file('file.kdbx', $key, inner_format =&gt; 'Raw');
    # OR
    File::KDBX::Dumper-&gt;dump_file('file.kdbx', $key,
        kdbx =&gt; $kdbx,
        inner_format =&gt; 'Raw',
    );</code></pre><h2>DESCRIPTION</h2>
<p>A typical KDBX file is made up of an outer section (with headers) and an inner section (with the body). The inner section is usually dumped using File::KDBX::Dumper::XML, but you can use the <b>File::KDBX::Dumper::Raw</b> dumper to just write some arbitrary data as the body content. The result won't necessarily be parseable by typical KeePass implementations, but it can be read back using File::KDBX::Loader::Raw. It's a way to encrypt any file with the same high level of security as a KDBX database.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

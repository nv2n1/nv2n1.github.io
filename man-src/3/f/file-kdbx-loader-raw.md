---
title: "File::KDBX::Loader::Raw(3)"
name: "file-kdbx-loader-raw"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-loader-raw/"
description: "File::KDBX::Loader::Raw – A no-op loader that doesn't do any parsing"
---

<p>File::KDBX::Loader::Raw – A no-op loader that doesn't do any parsing</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Loader;
    my $kdbx = File::KDBX::Loader-&gt;load_file('file.kdbx', $key, inner_format =&gt; 'Raw');
    print $kdbx-&gt;raw;</code></pre><h2>DESCRIPTION</h2>
<p>A typical KDBX file is made up of an outer section (with headers) and an inner section (with the body). The inner section is usually loaded using File::KDBX::Loader::XML, but you can use the <b>File::KDBX::Loader::Raw</b> loader to not parse the body at all and just get the raw body content. This can be useful for debugging or creating KDBX files with arbitrary content (see File::KDBX::Dumper::Raw).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "File::KDBX::IO(3)"
name: "file-kdbx-io"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-io/"
description: "File::KDBX::IO – Base IO class for KDBX-related streams"
---

<p>File::KDBX::IO – Base IO class for KDBX-related streams</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>This is a IO::Handle subclass which provides self-tying and buffering. It currently provides an interface for subclasses that is similar to PerlIO::via, but this is subject to change. Don't depend on this outside of the File::KDBX distribution. Currently-available subclasses:</p>
<ul> <li>File::KDBX::IO::Crypt</li> <li>File::KDBX::IO::HashBlock</li> <li>File::KDBX::IO::HmacBlock</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

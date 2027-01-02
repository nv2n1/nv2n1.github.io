---
title: "File::KDBX::IO::HashBlock(3)"
name: "file-kdbx-io-hashblock"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-io-hashblock/"
description: "File::KDBX::IO::HashBlock – Hash block stream IO handle"
---

<p>File::KDBX::IO::HashBlock – Hash block stream IO handle</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>Writing to a hash-block handle will transform the data into a series of blocks. Each block is hashed, and the hash is included with the block in the stream.</p>
<p>Reading from a handle, each hash block will be verified as the blocks are disassembled back into a data stream.</p>
<p>This format helps ensure data integrity of KDBX3 files.</p>
<p>Each block is encoded thusly:</p>
<ul> <li>Block index - Little-endian unsigned 32-bit integer, increments starting with 0</li> <li>Hash - 32 bytes</li> <li>Block size - Little-endian unsigned 32-bit (counting only the data)</li> <li>Data - String of bytes</li>
</ul>
<p>The terminating block is an empty block where hash is 32 null bytes, block size is 0 and there is no data.</p> <h2>ATTRIBUTES</h2> <h3>algorithm</h3>
<p>Digest algorithm in hash-blocking the stream (default: &quot;SHA-256&quot;)</p> <h3>block_size</h3>
<p>Desired block size when writing (default: $File::KDBX::IO::HashBlock::BLOCK_SIZE or 1,048,576 bytes)</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $fh = File::KDBX::IO::HashBlock-&gt;new(%attributes);
    $fh = File::KDBX::IO::HashBlock-&gt;new($fh, %attributes);
</pre>
<p>Construct a new hash-block stream IO handle.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

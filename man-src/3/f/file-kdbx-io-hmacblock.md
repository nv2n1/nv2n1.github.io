---
title: "File::KDBX::IO::HmacBlock(3)"
name: "file-kdbx-io-hmacblock"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-io-hmacblock/"
description: "File::KDBX::IO::HmacBlock – HMAC block stream IO handle"
---

<p>File::KDBX::IO::HmacBlock – HMAC block stream IO handle</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>Writing to a HMAC-block stream handle will transform the data into a series of blocks. An HMAC is calculated for each block and is included in the output.</p>
<p>Reading from a handle, each block will be verified and authenticated as the blocks are disassembled back into a data stream.</p>
<p>This format helps ensure data integrity and authenticity of KDBX4 files.</p>
<p>Each block is encoded thusly:</p>
<ul> <li>HMAC - 32 bytes, calculated over [block index (increments starting with 0), block size and data]</li> <li>Block size - Little-endian unsigned 32-bit (counting only the data)</li> <li>Data - String of bytes</li>
</ul>
<p>The terminating block is an empty block encoded as usual but block size is 0 and there is no data.</p> <h2>ATTRIBUTES</h2> <h3>block_size</h3>
<p>Desired block size when writing (default: $File::KDBX::IO::HmacBlock::BLOCK_SIZE or 1,048,576 bytes)</p> <h3>key</h3>
<p>HMAC-SHA256 key for authenticating the data stream (required)</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $fh = File::KDBX::IO::HmacBlock-&gt;new(%attributes);
    $fh = File::KDBX::IO::HmacBlock-&gt;new($fh, %attributes);
</pre>
<p>Construct a new HMAC-block stream IO handle.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

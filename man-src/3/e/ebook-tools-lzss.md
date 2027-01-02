---
title: "EBook::Tools::LZSS(3)"
name: "ebook-tools-lzss"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-lzss/"
description: "EBook::Tools::LZSS – Lempel-Ziv-Storer-Szymanski compression and decompression"
---

<p>EBook::Tools::LZSS – Lempel-Ziv-Storer-Szymanski compression and decompression</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::LZSS;
 my $lzss = EBook::Tools::LZSS-&gt;new(lengthbits =&gt; 3,
                                    offsetbits =&gt; 14,
                                    windowinit =&gt; 'the man');
 my $textref = $lzss-&gt;uncompress(\$data);</code></pre><h2>CONSTRUCTOR AND INITIALIZATION</h2> <h3>new(%args)</h3>
<p>Instantiates a new EBook::Tools::LZSS object.</p>
<p><i>Arguments</i></p>
<p>All arguments are optional, but must be identical between compression and decompression for the result to be valid.</p>
<ul> <li>&quot;lengthbits&quot; <p>The number of bits used to encode the length of a LZSS reference. If not specified defaults to 4 bits.</p> <p>The eBookwise .IMP format typically compresses with 3 length bits.</p> <p>Note that the actual length of the LZSS reference in bytes is greater than the value stored in the length bits. The actual number of bytes returned is the decoded length bits value plus &quot;maxuncoded&quot; plus 1,</p> </li> <li>&quot;offsetbits&quot; <p>The number of bits used to encode the offset to a LZSS reference. This also determines the size of the sliding window of reference data. If not specified, it defaults to 12 bits (4096-byte window).</p> <p>The eBookwise .IMP format typically compresses with 14 offset bits (16384-byte window).</p> </li> <li>&quot;windowinit&quot; <p>A string used to initalize the sliding window. If specified, this string MUST be the same length as the window size, or the subroutine will croak. If not specified, the window will be initialized with spaces.</p> </li> <li>&quot;windowstart&quot; <p>The first byte position in the window that will be overwritten by decoded text. If not specified, defaults to 0.</p> </li> <li>&quot;maxuncoded&quot; <p>The maximum number of uncoded bytes (?). This currently isn't used for that purpose, but determines the actual length of a LZSS reference.</p> </li> <li>&quot;screwybits&quot; <p>If set to true and the number of offset bits is greater than 8, then the offset bits will be read first in a chunk of 8 for the least significant bits, and then the remaining bits will be read and use as the most significant bits. This seems to be necessary for compatibility with Michael Dipperstein's LZSS C compression library but does not hold true for IMP e-book LZSS decompression.</p> </li> <li>&quot;verbose&quot; <p>If set to true, compression and uncompression will provide additional status feedback on STDOUT.</p> </li>
</ul> <h2>METHODS</h2> <h3>uncompress(\$dataref)</h3>
<p>Takes a reference to a compressed data string, uncompresses the data string and returns a reference to the uncompressed string.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Compression not yet implemented.</li> <li>The LZSS algorithm isn't documented in the POD.</li> <li>Once compression is implemented and the algorithm is documented, this module is a good candidate for being forked off into its own project. Relying on it to keep its current name may be unwise.</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p>
<p>The design of this module was based on the C LZSS library by Michael Dipperstein, version 0.5.2, at http://michael.dipperstein.com/lzss/</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2.</p>

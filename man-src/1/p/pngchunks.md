---
title: "pngchunks(1)"
name: "pngchunks"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngchunks/"
description: "pngchunks – print information embedded into a PNG file"
---

<p>pngchunks – print information embedded into a PNG file</p> <h2>SYNOPSIS</h2>
<pre><code> pngchunks</code></pre><h2>DESCRIPTION</h2>
<p>pngchunks is a program that displays informations from files created according to the Portable Network Graphics file format.</p> <h2>EXAMPLE</h2>
<pre>       pngchunks input.png Chunk: Data Length 13 (max 2147483647), Type 1380206665 [IHDR]
         Critical, public, PNG 1.2 compliant, unsafe to copy
         IHDR Width: 256
         IHDR Height: 256
         IHDR Bitdepth: 8
         IHDR Colortype: 2
         IHDR Compression: 0
         IHDR Filter: 0
         IHDR Interlace: 0
         IHDR Compression algorithm is Deflate
         IHDR Filter method is type zero (None, Sub, Up, Average, Paeth)
         IHDR Interlacing is disabled
         Chunk CRC: -753909967 Chunk: Data Length 6 (max 2147483647), Type 1145523042 [bKGD]
         Ancillary, public, PNG 1.2 compliant, unsafe to copy
         ... Unknown chunk type
         Chunk CRC: 554438993 Chunk: Data Length 9 (max 2147483647), Type 1935231088 [pHYs]
         Ancillary, public, PNG 1.2 compliant, safe to copy
         ... Unknown chunk type
         Chunk CRC: -757235972 Chunk: Data Length 7 (max 2147483647), Type 1162692980 [tIME]
         Ancillary, public, PNG 1.2 compliant, unsafe to copy
         ... Unknown chunk type
         Chunk CRC: 429243611 Chunk: Data Length 831 (max 2147483647), Type 1413563465 [IDAT]
         Critical, public, PNG 1.2 compliant, unsafe to copy
         IDAT contains image data
         Chunk CRC: 1406256926 Chunk: Data Length 0 (max 2147483647), Type 1145980233 [IEND]
         Critical, public, PNG 1.2 compliant, unsafe to copy
         IEND contains no data
         Chunk CRC: -1371381630</pre> <h2>SEE ALSO</h2>
<p>pngchunkdesc(1), pngcp(1), pnginfo(1).</p> <h2>VERSION</h2>
<p>This documentation is for <b>pngtools</b> 1.0.</p> <h2>AUTHOR</h2>
<p><b>pngtools</b> was written by Michael Still and is released under the GNU GPL. The project is hosted at https://github.com/mikalstill/pngtools.</p> <h2>BUGS</h2>
<p>Please report bugs at https://github.com/mikalstill/pngtools/issues.</p>

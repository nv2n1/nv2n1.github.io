---
title: "pngchunkdesc(1)"
name: "pngchunkdesc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngchunkdesc/"
description: "pngchunkdesc – decode information embedded into a PNG chunk name"
---

<p>pngchunkdesc – decode information embedded into a PNG chunk name</p> <h2>SYNOPSIS</h2>
<pre><code> pngchunkdesc</code></pre><h2>DESCRIPTION</h2>
<p>PNGfiles are based around a series of chunks, which embody the information stored in the image file. These chunks have four character ASCII names, where the case of each letter stores additional information.</p>
<p>This program decodes the case information in the chunk names, and displays it. The program reads chunk names from stdin, and write chunk descriptions to stdout.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tiffinfo/">tiffinfo</a>(1) pnginfo(1)</p> <h2>VERSION</h2>
<p>This documentation is for <b>pngtools</b> 1.0.</p> <h2>AUTHOR</h2>
<p><b>pngtools</b> was written by Michael Still and is released under the GNU GPL. The project is hosted at https://github.com/mikalstill/pngtools.</p> <h2>BUGS</h2>
<p>Please report bugs at https://github.com/mikalstill/pngtools/issues.</p>

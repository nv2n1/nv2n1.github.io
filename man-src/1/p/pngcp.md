---
title: "pngcp(1)"
name: "pngcp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngcp/"
description: "pngcp – create a new PNG file, having changed some attributes"
---

<p>pngcp – create a new PNG file, having changed some attributes</p> <h2>SYNOPSIS</h2>
<pre><code> pngcp [-d &lt;depth&gt;] [-s &lt;samples per pixel&gt;] &lt;input filename&gt; &lt;output filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pngcp</b> create a new PNG file using the image data from the input file. The output file will have the bitdepth and number of samples per pixel as specified on the command line. There are limits on what is a valid combination imposed by the PNG specification -- <b>pngcp</b> will inform you of invalid combinations.</p>
<p>Samples with more than eight bits are not correctly handled at the moment.</p> <h2>RETURNS</h2>
<p>Nothing</p> <h2>EXAMPLE</h2>
<pre>pngcp toucan.png new.png</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tiffcp/">tiffcp</a>(1) pngchunkdesc(1) pnginfo(1)</p> <h2>VERSION</h2>
<p>This documentation is for <b>pngtools</b> 1.0.</p> <h2>AUTHOR</h2>
<p><b>pngtools</b> was written by Michael Still and is released under the GNU GPL. The project is hosted at https://github.com/mikalstill/pngtools.</p> <h2>BUGS</h2>
<p>Please report bugs at https://github.com/mikalstill/pngtools/issues.</p>

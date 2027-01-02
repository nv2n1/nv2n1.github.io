---
title: "ff2jpg(1)"
name: "ff2jpg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ff2jpg/"
description: "ff2jpg – convert farbfeld to JPG"
---

<p><code>ff2jpg</code> – convert farbfeld to JPG</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ff2jpg</code></td> <td>[<code>-b</code> <var>colour</var>] [<code>-o</code>] [<code>-q</code> <var>quality</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ff2jpg</code> reads a farbfeld(5) image from stdin, converts it to JPG (8-bit RGB) and writes the result to stdout.</p>
<p>In case of an error <code>ff2jpg</code> writes a diagnostic message to stderr.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-b</code> <var>colour</var></dt> 
<dd>Blend the transparent colours with <var>colour</var> specified as rgb, rrggbb or rrrrggggbbbb. The default is fff.</dd> 
<dt><code>-o</code></dt> 
<dd>Optimize the Huffman table, which reduces the file size but takes longer.</dd> 
<dt><code>-q</code> <var>quality</var></dt> 
<dd>Set the output <var>quality</var> ranging from 0 to 100. The default is 85.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>ff2jpg</code> &lt; image.ff &gt; image.jpg</p>
<p>$ bunzip2 &lt; image.ff.bz2 | <code>ff2jpg</code> -b 0f0 -q 90 &gt; image.jpg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>

---
title: "minizip(1)"
name: "minizip"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minizip/"
description: "minizip – create ZIP archives"
---

<p>minizip – create ZIP archives</p> <h2>SYNOPSIS</h2>
<pre><code>minizip [-o] zipfile [ " files" ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>minizip</b> is a simple tool which allows the creation of compressed file archives in the ZIP format used by the MS-DOS utility PKZIP. It was written as a demonstration of the <i><a href="/docs/linux/man/3-zlib/">zlib</a></i>(3) library and therefore lack many of the features of the <i><a href="/docs/linux/man/1-zip/">zip</a></i>(1) program.</p> <h2>OPTIONS</h2>
<p>The first argument supplied is the name of the ZIP archive to create or -o in which case it is ignored and the second argument treated as the name of the ZIP file. If the ZIP file already exists it will be overwritten.</p>
<p>Subsequent arguments specify a list of files to place in the ZIP archive. If none are specified then an empty archive will be created.</p> <h2>SEE ALSO</h2>
<p><b>miniunzip</b>(1), <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This program was written by Gilles Vollant. This manual page was written by Mark Brown &lt;broonie@sirena.org.uk&gt;.</p>

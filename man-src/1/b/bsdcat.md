---
title: "bsdcat(1)"
name: "bsdcat"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsdcat/"
description: "bsdcat – expand files to standard output"
---

<p><code>bsdcat</code> – expand files to standard output</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bsdcat</code></td> <td>[options] [files]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bsdcat</code> expands files to standard output.</p> <h2>OPTIONS</h2>
<p><code>bsdcat</code> typically takes a filename as an argument or reads standard input when used in a pipe. In both cases decompressed data is written to standard output.</p> <h2>EXAMPLES</h2>
<p>To decompress a file:</p>

<p><code>bsdcat example.txt.gz &gt; example.txt</code></p>
<p>To decompress standard input in a pipe:</p>

<p><code>cat example.txt.gz | bsdcat &gt; example.txt</code></p>
<p>Both examples achieve the same results - a decompressed file by redirecting output.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzcat/">bzcat</a>(1), <a href="/docs/linux/man/1-uncompress/">uncompress</a>(1), <a href="/docs/linux/man/1-xzcat/">xzcat</a>(1), <a href="/docs/linux/man/1-zcat/">zcat</a>(1), <a href="/docs/linux/man/5-libarchive-formats/">libarchive-formats</a>(5)</p>

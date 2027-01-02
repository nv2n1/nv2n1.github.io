---
title: "hex2cmd(1)"
name: "hex2cmd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hex2cmd/"
description: "hex2cmd – convert Intel hex format to TRS-80 CMD format"
---

<p><b>hex2cmd</b> - convert Intel hex format to TRS-80 CMD format</p> <h2>Synopsis</h2>
<pre><code>hex2cmd [infile]</code></pre><h2>Description</h2>
<p><b>hex2cmd</b> reads the specified <i>infile</i> (or standard input if none is given) in Intel hex format (also known as S-record format), and writes a TRS-80 CMD file to standard output. An S-record that asks for 0 bytes to be loaded at address <i>A</i> sets the transfer address (entry point) of the CMD file to <i>A</i>; otherwise the CMD file is given no transfer address.</p> <h2>Author</h2>
<p><b>hex2cmd</b> was written by Timothy Mann.</p> <h2>See also</h2>
<p><b>xtrs</b>(1)</p>
<p>The <a href="http://www.tim-mann.org/misosys.html"><i>LDOS Quarterly</i>, April 1, 1982 (Vol 1, No 4)</a>, has documentation of the TRS-80 DOS CMD file format.</p>

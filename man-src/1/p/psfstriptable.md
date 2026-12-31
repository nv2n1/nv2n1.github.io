---

title: "psfstriptable(1)"
name: "psfstriptable"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psfstriptable/"
description: "psfstriptable – remove the embedded Unicode character table from a console font"
---

<p>psfstriptable – remove the embedded Unicode character table from a console font</p> <h2>SYNOPSIS</h2>
<pre><code>psfstriptable fontfile outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>psfstriptable</b> reads a .psf format console font from <i>fontfile</i>, removes the embedded Unicode font table if there is one, and writes the result to <i>outfile</i>. An input file name of &quot;-&quot; denotes standard input, and an output file name of &quot;-&quot; denotes standard output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8), <b><a href="/docs/linux/man/1-psfaddtable/">psfaddtable</a></b>(1), <b><a href="/docs/linux/man/1-psfgettable/">psfgettable</a></b>(1), <b><a href="/docs/linux/man/1-psfxtable/">psfxtable</a></b>(1)</p>

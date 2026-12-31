---

title: "mscompress(1)"
name: "mscompress"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mscompress/"
description: "mscompress – compress data using LZ77 algorithm"
---

<p>mscompress – compress data using LZ77 algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>mscompress [ -h ]
mscompress [ -V ]
mscompress [ name ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mscompress</i> reduces the size of the named files using Lempel-Ziv coding (LZ77). Each input file is compressed to file eding with underscore and original file remains untouched. Output files then can be decompressed using Microsoft <b>EXPAND.EXE</b> utility or <a href="/docs/linux/man/1-msexpand/">msexpand</a>(1). In other words, <a href="/docs/linux/man/1-mscompress/">mscompress</a>(1) is binary compatible with Microsoft's <b>COMPRESS.EXE</b></p>
 <h2>BUGS</h2>
<p><b>Mscompress</b> cannot compress standard input as <a href="/docs/linux/man/1-gzip/">gzip</a>(1) or <a href="/docs/linux/man/1-compress/">compress</a>(1) do.</p>
 <h2>AUTHORS</h2>
<p>This program is written by Martin Hinner, &lt;mhi@penguin.cz&gt; <br/> Algorithm &amp; data structures by M. Winterhoff &lt;100326.2776@compuserve.com&gt;</p>
 <h2>DOWNLOAD</h2>
<p>mscompress package is available at ftp.penguin.cz/pub/users/mhi/.</p>

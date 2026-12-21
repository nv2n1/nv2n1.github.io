---

title: "xzmore(1)"
name: "xzmore"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xzmore/"
description: "xzmore, lzmore – view xz or lzma compressed (text) files"
---

<p>xzmore, lzmore – view xz or lzma compressed (text) files</p> <h2>SYNOPSIS</h2>
<pre><code>xzmore [file...]
  
  lzmore [file...] (DEPRECATED)</code></pre><h2>DESCRIPTION</h2>
<p><b>xzmore</b> displays text from compressed files to a terminal using <b><a href="/docs/linux/man/1-more/">more</a></b>(1). Files supported by <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) are decompressed; other files are assumed to be in uncompressed form already. If no <i>files</i> are given, <b>xzmore</b> reads from standard input. See the <b><a href="/docs/linux/man/1-more/">more</a></b>(1) manual for the keyboard commands.</p>
<p>Note that scrolling backwards might not be possible depending on the implementation of <b><a href="/docs/linux/man/1-more/">more</a></b>(1). This is because <b>xzmore</b> uses a pipe to pass the decompressed data to <b><a href="/docs/linux/man/1-more/">more</a></b>(1). <b><a href="/docs/linux/man/1-xzless/">xzless</a></b>(1) uses <b><a href="/docs/linux/man/1-less/">less</a></b>(1) which provides more advanced features.</p>
<p>The command <b>lzmore</b> is provided for backward compatibility with LZMA Utils. It is deprecated and will be removed in a future version.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PAGER</b></dt> 
<dd>If <b>PAGER</b> is set, its value is used as the pager instead of <b><a href="/docs/linux/man/1-more/">more</a></b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-xzless/">xzless</a></b>(1), <b><a href="/docs/linux/man/1-zmore/">zmore</a></b>(1)</p>

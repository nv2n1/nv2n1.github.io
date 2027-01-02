---
title: "ttyrec2ansi(1)"
name: "ttyrec2ansi"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttyrec2ansi/"
description: "ttyrec2ansi – ttyrec to ansi converter"
---

<p>ttyrec2ansi – ttyrec to ansi converter</p> <h2>SYNOPSIS</h2>
<pre><code>ttyrec2ansi &lt; log.ttyrec &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ttyrec2ansi</b> will strip the timing information from .ttyrec files, retaining all ANSI codes. You can then convert them to plain text using <b>ansi2txt</b> or, if they contain nothing but color codes, to HTML using <b>ansi2html</b> .</p> <h2>SEE ALSO</h2>
<p><b>ansi2txt</b>(1), <b>ansi2html</b>(1).</p>

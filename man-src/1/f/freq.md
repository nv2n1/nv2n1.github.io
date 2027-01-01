---
title: "freq(1)"
name: "freq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freq/"
description: "freq – print histogram of character frequencies"
---

<p>freq – print histogram of character frequencies</p> <h2>SYNOPSIS</h2>
<pre><code>freq [ -dxocr ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Freq</i> reads the given files (default standard input) and prints histograms of the character frequencies. By default, <i>freq</i> counts each byte as a character; under the <b>-r</b> option it instead counts <small>UTF</small> sequences, that is, runes.</p>
<p>Each non-zero entry of the table is printed preceded by the byte value, in decimal, octal, hex, and Unicode character (if printable). If any options are given, the <b>-d</b>, <b>-x</b>, <b>-o</b>, <b>-c</b> flags specify a subset of value formats: decimal, hex, octal, and character, respectively.</p> <h2>SOURCE</h2>
<p><b>/src/cmd/freq.c</b></p> <h2>SEE ALSO</h2>
<p><i>utf</i>(7), <i><a href="/docs/linux/man/1-wc/">wc</a></i>(1)</p>

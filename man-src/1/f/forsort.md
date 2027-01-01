---
title: "forsort(1)"
name: "forsort"
section: "1"
letter: "f"
url: "/docs/linux/man/1-forsort/"
description: "forsort – Protect text from 7-bit only sort command."
---

<p>forsort – Protect text from 7-bit only sort command.</p> <h2>SYNOPSIS</h2>
<pre><code>forsort [-7|-8] filename</code></pre><h2>DESCRIPTION</h2>
<p>Protects 8-bit text from 7-bit-only <b>sort</b> command.</p>
<p>Input is taken from standard input, and output is given to standard output.</p>
 <h2>OPTIONS</h2>
<p><b>-7</b> Encodes 8-bit input to 7-bit text.</p>
<p><b>-8</b> Decodes from encoded 7-bit to 8-bit text.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Junichi Uekawa (dancer@debian.org) for Debian GNU/Linux and may be used by others.</p>

---
title: "zgz(1)"
name: "zgz"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zgz/"
description: "zgz – Frankenstein's compressor"
---

<p>zgz – Frankenstein's compressor</p> <h2>SYNOPSIS</h2>
<pre><code>zgz [options] &lt; file &gt; file.gz</code></pre><h2>DESCRIPTION</h2>
<p>This program is an unholy combination of the BSD gzip program, a modified GNU gzip that supports setting an arbitrary file name and timestamp, and an old, rotting version of bzip2 that we dug up somewhere at midnight. Only the bits to do with file compression were kept.</p>
<p>There are many arcane options which aid pristine-gz(1) in re-animating files. Use --help to see all the gory details.</p> <h2>AUTHOR</h2>
<p>Matthew R. Green, Jean-loup Gailly, Julian R Seward, Faidon Liambotis, Josh Triplett, Joey Hess</p>
<p>Note that several of the above donors would be very surprised at finding parts of themselves ... er, their work ... shambling around here. Please direct correspondence and/or flaming pitchforks to the pristine-tar maintainers.</p>

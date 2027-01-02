---
title: "sndfile-mix-to-mono(1)"
name: "sndfile-mix-to-mono"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-mix-to-mono/"
description: "sndfile-mix-to-mono – mix a multi-channel sound file to mono"
---

<p>sndfile-mix-to-mono – mix a multi-channel sound file to mono</p> <h2>SYNOPSIS</h2>
<pre><code>sndfile-mix-to-mono &lt;multi-channel input file&gt; &lt;mono output file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>sndfile-mix-to-mono reads a multi-channel input file and writes a single channel output file consisting of all of the input channels mixed together (like a audio mixing desk would do). The input and output files are read/written using libsndfile (http://www.mega-nerd.com/libsndfile/).</p>
<p>The format of the output file is determined by the filename extension of the output file.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Erik de Castro Lopo &lt;erikd@mega-nerd.com&gt;.</p>

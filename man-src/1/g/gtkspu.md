---
title: "gtkspu(1)"
name: "gtkspu"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtkspu/"
description: "gtkspu – Decodes and displays MPEG2 Sub Picture Unit (SPU) streams"
---

<p>gtkspu – Decodes and displays MPEG2 Sub Picture Unit (SPU) streams</p> <h2>SYNOPSIS</h2>
<pre><code>gtkspu { file } [ which ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gtkspu</b> decodes and displays MPEG2 Sub Picture Unit (SPU) streams. SPU streams normally occur in DVD .VOB files. Examples of SPUs are overlays, subtitles, and DVD menus.</p>
<p>Most likely you will use the <b>mpegcat</b> utility to extract the SPU streams. Instructions for extraction of SPU streams can be found in the man page for <b>mpegcat</b>.</p>
<p>Given an SPU file &quot;dump.spu&quot; extracted with <b>mpegcat</b>, you can run <b>gtkspu</b> multiple times to view its contents:</p>

<pre>        $ <b>gtkspu dump.spu 0</b>
        $ <b>gtkspu dump.spu 1</b>
        $ <b>gtkspu dump.spu 2</b>
        ...
     </pre> <h2>AUTHOR</h2>
<p>Kees Cook, &lt;kees@outflux.net&gt;</p> <h2>SEE ALSO</h2>
<p>mpegcat(1), gopchop(1)</p>

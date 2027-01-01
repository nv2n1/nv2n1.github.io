---
title: "whisper-auto-resize(1)"
name: "whisper-auto-resize"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whisper-auto-resize/"
description: "whisper-auto-resize – automatically change the retention rates of whisper files"
---

<p>whisper-auto-resize – automatically change the retention rates of whisper files</p> <h2>SYNOPSIS</h2>
<pre><code>whisper-auto-resize storagePath configPath</code></pre><h2>DESCRIPTION</h2>
<p>This command automatically changes the retention rates (using <b><a href="/docs/linux/man/1-whisper-resize/">whisper-resize</a>(1)</b> of multiple whisper files according to provided whisper configuration.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--doit</b></dt> 
<dd>Really act on files.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not display debugging info.</dd> 
<dt><b>--subdir</b></dt> 
<dd>Only process a sub directory of whisper files.</dd> 
<dt><b>--confirm</b></dt> 
 
<dt><b>-x, --extra-args</b></dt> 
<dd>pass extra arguments to <b><a href="/docs/linux/man/1-whisper-resize/">whisper-resize</a>(1)</b></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-whisper-resize/">whisper-resize</a>(1)</b></p> <h2>AUTHOR</h2>
<p><b>whisper</b> is a fixed size database, created by Chris Davis.</p>
<p>This manual page was written by Alexandre Rossi &lt;niol@zincube.net&gt;, for the Debian project (but may be used by others).</p>

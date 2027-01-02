---
title: "kc2raw(1)"
name: "kc2raw"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kc2raw/"
description: "kc2raw – convert KC files to KC memory dumps"
---

<p>kc2raw – convert KC files to KC memory dumps</p>
 <h2>SYNOPSIS</h2>
<pre><code>kc2raw &lt;infile&gt; &lt;outfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>kc2raw</b> converts the following file types to KC memory dumps. Those files only represent a memory snapshot without any header.</p>

<p><i>1)</i> files used by the KC emulator by Arne Fitzenreiter (usually named .TAP)</p>
<p><i>2)</i> files used by the GEMINI-SOFT KC emulator (usually named .GPF for machine code files and .GBF for basic files)</p>
<p><i>3)</i> BASIC files (usually named .SSS)</p>
<p><i>4)</i> KC image files that contain the data written by the KC tape routines without block number and checksum (usually named .KCC or .KCB where the .KCB files are BASIC files with an autostart routine)</p>
 <h2>BUGS</h2>
<p>Basic files are not handled properly.</p>
 <h2>SEE ALSO</h2>
<p>kcemu(1x), kctape(1), kc2tap(1), kc2wav(1), kc2img(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Torsten Paul &lt;Torsten.Paul@gmx.de&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

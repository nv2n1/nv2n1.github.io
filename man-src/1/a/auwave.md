---
title: "auwave(1)"
name: "auwave"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auwave/"
description: "auwave – demonstrates the use of waveforms"
---

<p>auwave – demonstrates the use of waveforms</p> <h2>SYNOPSIS</h2>
<pre><code>auwave [-audio servername]</code></pre><h2>DESCRIPTION</h2>
<p><i>auwave</i> demonstrates the use of waveform elements. The user can interactively select any waveform supported by the server and control its frequency and volume. Additionally, the gain of the output device can be modified.</p> <h2>AUWAVE AND THE ATHENA WIDGET SET</h2>
<p><i>auwave</i> uses the X Toolkit Intrinsics and the Athena Widget Set. For more information, see the Athena Widget Set documentation.</p> <h2>ENVIRONMENT</h2>
<p>In addition to the standard toolkit environment variables, the following environment variables are used by <i>auwave</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-audio</i> is not specified on the command line. If this variable is not set and the <i>-audio</i> is not specified on the command line, <i>auwave</i> will attempt to connect to the audio server running on the X Window System display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), X(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>

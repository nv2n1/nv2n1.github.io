---
title: "ingests(1)"
name: "ingests"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ingests/"
description: "ingests – Build an auxiliary file for multicat"
---

<p>ingests – Build an auxiliary file for multicat</p> <h2>SYNOPSIS</h2>
<pre><code>ingests -p &lt;PCR PID&gt; [-m &lt;payload size&gt;]&gt;] &lt;input ts&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Ingests is a companion application designed to manipulate TS files. It reads the PCR values of the file, and builds the auxiliary file that is necessary for multicat. The combination of ingests and multicat makes a simple and efficient TS file streamer.</p> <h2>OPTIONS</h2>
<p><b>-h</b> Show summary of options</p>
<dl> 
<dt><b>-m</b> &lt;payloadsize&gt;</dt> 
<dd>Size of the payload</dd> 
<dt><b>-p</b> &lt;PCR PID&gt;</dt> 
<dd>PCR PID to use</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>aggregartp</b>(1). <b>reordertp</b>(1). <b>multicat</b>(1), <b>offsets</b>(1). <br/> Read the README file for more information about the configuration of ingests.</p> <h2>AUTHOR</h2>
<p>ingests was written by Christophe Massiot.</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This manual page was written by Rémi Duraffort &lt;ivoire at videolan dot org&gt;, for the Debian project (and may be used by others).</p>

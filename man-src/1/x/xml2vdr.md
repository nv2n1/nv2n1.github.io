---
title: "xml2vdr(1)"
name: "xml2vdr"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2vdr/"
description: "xml2vdr – Convert XML DVB-SI files to a VDR channel list"
---

<p>xml2vdr – Convert XML DVB-SI files to a VDR channel list</p> <h2>SYNOPSIS</h2>
<pre><code>xml2vdr filename.xmlstat</code></pre><h2>DESCRIPTION</h2>
<p><b>xml2vdr</b> is a simple utility to convert XML DVB-SI files into a channel list for VDR.</p>

<p>You can get DVB-SI output for a satellite by using dvbtune:</p>
<p>dvbtune -i</p>
<p>will generate the appropriate XML output to standard output.</p>

 <h2></h2> <h2>OPTIONS</h2>
<p>The following options are understood by <b>xml2vdr</b>:</p>

<dl> 
<dt>--help</dt> 
<dd>Print help message  </dd> 
<dt>--version</dt> 
<dd>Print version string  </dd>
</dl> <h2>SEE ALSO</h2>
<p>dvbtune(1), <a href="/docs/linux/man/1-vdr/">vdr</a>(1), <a href="/docs/linux/man/1-szap/">szap</a>(1).</p> <h2>AUTHOR</h2>
<p><b>xml2vdr</b> was written by Dave Chapman dave@dchapman.org.</p>

<p>This manual page was written by Alastair McKinstry mckinstry@computer.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p>

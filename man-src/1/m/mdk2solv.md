---
title: "mdk2solv(1)"
name: "mdk2solv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdk2solv/"
description: "mdk2solv – convert files in Mandriva synthesis format into a solv file"
---

<p>mdk2solv – convert files in Mandriva synthesis format into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>mdk2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The mdk2solv tool reads Mandriva synthesis data (<b>hdlist</b>) from stdin, and writes it as solv file to standard output.</p>
<p><b>-i</b> <i>INFO.xml</i></p>
<p>Also read the info file containing url, license, and src information from the specified xml file.</p>
<p><b>-f</b> <i>FILES.xml</i></p>
<p>Also read filelist information from the specified xml file.</p> <h2>SEE ALSO</h2>
<p>genhdlist2(1)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>

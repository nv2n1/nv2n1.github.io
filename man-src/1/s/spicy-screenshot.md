---
title: "spicy-screenshot(1)"
name: "spicy-screenshot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spicy-screenshot/"
description: "spicy-screenshot – Spice screen-shot capture tool"
---

<p>spicy-screenshot – Spice screen-shot capture tool</p> <h2>SYNOPSIS</h2>
<pre><code>spicy-screenshot [--uri=&lt;uri&gt;] [-h, --host=&lt;host&gt;] [-p, --port=&lt;port&gt;] [-s, --secure-port=&lt;port&gt;] [-w, --password=&lt;password&gt;] [-o, --out-file=&lt;filename&gt;] [--version] [-?, --help]</code></pre><h2>DESCRIPTION</h2>
<p>spicy-screenshot connects to Spice server and capture screen-shot to a ppm format file, the default file name is snappy.ppm</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--uri= &lt;uri&gt;</b></dt> 
<dd>Spice server uri.</dd> 
<dt><b>-h, --host=&lt;host&gt;</b></dt> 
<dd>Spice server address.</dd> 
<dt><b>-p, --port=&lt;port&gt;</b></dt> 
<dd>Spice server port</dd> 
<dt><b>-s, --secure-port=&lt;port&gt;</b></dt> 
<dd>Spice server secure port</dd> 
<dt><b>-w, --password=&lt;password&gt;</b></dt> 
<dd>Spice server password</dd> 
<dt><b>-o, --out-file=&lt;filename&gt;</b></dt> 
<dd>Output file name (default snappy.ppm)</dd> 
<dt><b>--version</b></dt> 
<dd>Display spicy-screenshot version</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Display help information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>spicec</b>(1) <b>spicy</b>(1)</p>
<dl> 
<dt>Spice related documents can be found at http://www.spice-space.org/documentation.html</dt> 

</dl> <h2>AUTHOR</h2>
<p>Spice project</p>
<p>This manual page was written by Liang Guo &lt;bluestonechina@gmail.com&gt;, for the Debian project (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>

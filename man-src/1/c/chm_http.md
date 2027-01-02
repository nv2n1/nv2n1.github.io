---
title: "chm_http(1)"
name: "chm_http"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chm_http/"
description: "chm_http – Simplistic web server to allow browsing of chm files without extracting them."
---

<p>chm_http – Simplistic web server to allow browsing of chm files without extracting them.</p> <h2>SYNOPSIS</h2>
<pre><code>chm_http [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>chm_http sets up a simplistic webserver that allows you to view the specified chm file through a regular web browser, without extracting them. In the words of the author it's &quot;probably badly broken&quot;, so use it with caution.</p> <h2>USAGE</h2>
<p>chm_http [--port=PORT] [--bind=IP] &lt;chmfile&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--port=</b><i>PORT</i></dt> 
<dd>PORT Specify the port for server</dd> 
<dt><b>--bind=</b><i>IP_ADDRESS</i></dt> 
<dd>Bind the server with IP ADDRESS</dd>
</dl> <h2>SEE ALSO</h2>
<p>Website: &lt;http://www.jedrea.com/chmlib/&gt;</p> <h2>AUTHOR</h2>
<p>chm_http was written by Jed Wing &lt;jedwin@ugcs.caltech.edu&gt;</p>
<p>This manual page was written by Bymin Cutler &lt;cutlerbc@simla.colostate.edu&gt; and formatted by Kartik Mistry &lt;kartik.mistry@gmail.com&gt;, for the Debian project (but may be used by others).</p>

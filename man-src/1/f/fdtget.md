---
title: "fdtget(1)"
name: "fdtget"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdtget/"
description: "fdtget – read values from device-tree"
---

<p><b>fdtget</b> - read values from device-tree</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/bin/fdtget &lt;options&gt; &lt;dt file&gt; [&lt;node&gt; &lt;property&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>Read values from device-tree. Each value is printed on a new line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print this help.</dd> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>Type of data</dd>
<dd>&lt;type&gt; s=string, i=int, u=unsigned, x=hex <br/> Optional modifier prefix: <br/> hh or b=byte, h=2 byte, l=4 byte (default)</dd></dl> <h2>AUTHOR</h2>
<p><b>fdtget</b> was written by The Chromium OS Authors.</p>
<p>This manual page was written by Héctor Orón &lt;zumbi@debian.org&gt;, for the Debian project (but may be used by others).</p>

---
title: "fdtput(1)"
name: "fdtput"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdtput/"
description: "fdtput – write a property value to a device-tree"
---

<p><b>fdtput</b> - write a property value to a device-tree</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/bin/fdtput &lt;options&gt; &lt;dt file&gt; &lt;&lt;node&gt; &lt;property&gt; [&lt;value&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Write a property value to a device-tree. The command line arguments are joined together into a single value.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print this help.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose: display each value decoded from command line</dd> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>Type of data</dd>
<dd>&lt;type&gt; s=string, i=int, u=unsigned, x=hex <br/> Optional modifier prefix: <br/> hh or b=byte, h=2 byte, l=4 byte (default)</dd></dl> <h2>AUTHOR</h2>
<p><b>fdtput</b> was written by The Chromium OS Authors.</p>
<p>This manual page was written by Héctor Orón &lt;zumbi@debian.org&gt;, for the Debian project (but may be used by others).</p>

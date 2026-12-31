---
title: "showconsolefont(8)"
name: "showconsolefont"
section: "8"
letter: "s"
url: "/docs/linux/man/8-showconsolefont/"
description: "showconsolefont – Show the current EGA/VGA console screen font"
---

<p>showconsolefont – Show the current EGA/VGA console screen font</p>
 <h2>SYNOPSIS</h2>
<pre><code>showconsolefont [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>showconsolefont</b> command outputs the current console font to stdout. On Linux 2.6.1 and later, the option <b>-C</b> allows one to indicate the console involved. Its argument is a pathname.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>don't print out the font table, just show: ROWSxCOLSxCOUNT and exit.</dd> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be more verbose.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8)</p>

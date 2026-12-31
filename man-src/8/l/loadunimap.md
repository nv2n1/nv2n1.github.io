---
title: "loadunimap(8)"
name: "loadunimap"
section: "8"
letter: "l"
url: "/docs/linux/man/8-loadunimap/"
description: "loadunimap – load the kernel unicode-to-font mapping table"
---

<p>loadunimap – load the kernel unicode-to-font mapping table</p> <h2>SYNOPSIS</h2>
<pre><code>loadunimap [options] [map]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>loadunimap</b> command is obsolete - its function is now built-in into <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8). However, for backwards compatibility it is still available as a separate command.</p>
<p>The program <b>loadunimap</b> loads the specified map in the kernel unicode-to-font mapping table. If no map is given <i>def</i> mapping table is assumed. The default extension (that can be omitted) is <i>.uni</i>.</p>
<p>On Linux 2.6.1 and later one can specify the console device using the <b>-C</b> option.</p>
<p>Usually one does not call <b>loadunimap</b> directly - its function is also built into <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save the old map to the <b>FILE</b>.</dd> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/unimaps</i></dt> 
<dd>The default directory for unicode mappings.</dd> 
<dt><i>/usr/share/unimaps/def.uni</i></dt> 
<dd>The default mapping file.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mapscrn/">mapscrn</a></b>(8), <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8)</p>

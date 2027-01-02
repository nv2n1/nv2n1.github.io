---
title: "icemulti(1)"
name: "icemulti"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icemulti/"
description: "icemulti – a tool for packing multiple bitstream files into one iCE40 multiboot image file"
---

<p><b>icemulti </b>- a tool for packing multiple bitstream files into one iCE40 multiboot image file <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>icemulti [options] input-files</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b><b>-c</b></b></dt> 
<dd>coldboot mode, power on reset image is selected by CBSEL0/CBSEL1</dd> 
<dt><b><b>-p0</b>, <b>-p1</b>, <b>-p2</b>, <b>-p3</b></b></dt> 
<dd>select power on reset image when not using coldboot mode</dd> 
<dt><b><b>-o</b> filename</b></dt> 
<dd>write output image to file instead of stdout</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose (repeat to increase verbosity)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>

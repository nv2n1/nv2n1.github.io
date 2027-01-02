---
title: "fosdd(1)"
name: "fosdd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fosdd/"
description: "fosdd – FOS dd"
---

<p>fosdd – FOS dd</p> <h2>SYNOPSIS</h2>
<pre><code>fosdd [options] device destination</code></pre><h2>DESCRIPTION</h2>
<p>Tool to convert floppy image to disk image and vice-versa.</p>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-l</b> <b>--force</b></dt> 
<dd>Overwrite the destination if exists.</dd> 
<dt><b>-l</b> <b>--fos-logger</b></dt> 
<dd>Turn ON the FOS logger.</dd> 
<dt><b>device</b></dt> 
<dd>/dev/fd0 for floppy disk <br/> /dev/sda for hard disk, etc, ... <br/> image.di for a floppy or disk image</dd> 
<dt><b>destination</b></dt> 
<dd>The destination to save the image.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Mathieu Schroeter &lt;mathieu@schroetersa.ch&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>mathieu@schroetersa.ch</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Mathieu Schroeter</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

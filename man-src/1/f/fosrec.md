---
title: "fosrec(1)"
name: "fosrec"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fosrec/"
description: "fosrec – FOS recovery"
---

<p>fosrec – FOS recovery</p> <h2>SYNOPSIS</h2>
<pre><code>fosrec [options] device destination</code></pre><h2>DESCRIPTION</h2>
<p>Tool to recovery files on a Smaky FOS disk.</p>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-a</b> <b>--harddisk</b></dt> 
<dd>Force an hard disk instead of the autodetection.</dd> 
<dt><b>-f</b> <b>--floppydisk</b></dt> 
<dd>Force a floppy disk instead of the autodetection.</dd> 
<dt><b>-l</b> <b>--fos-logger</b></dt> 
<dd>Turn ON the FOS logger.</dd> 
<dt><b>device</b></dt> 
<dd>/dev/fd0 for floppy disk <br/> /dev/sda for hard disk, etc, ...</dd> 
<dt><b>destination</b></dt> 
<dd>The destination to save the files.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Mathieu Schroeter &lt;mathieu@schroetersa.ch&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>mathieu@schroetersa.ch</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 Mathieu Schroeter</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

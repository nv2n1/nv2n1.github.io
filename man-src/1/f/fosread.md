---
title: "fosread(1)"
name: "fosread"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fosread/"
description: "fosread – FOS reader"
---

<p>fosread – FOS reader</p> <h2>SYNOPSIS</h2>
<pre><code>fosread [options] device mode [node] [path]</code></pre><h2>DESCRIPTION</h2>
<p>Tool for a read-only access on Smaky FOS.</p>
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
<dt><b>-u</b> <b>--undelete</b></dt> 
<dd>enable the undelete mode, even deleted files will be listed and sometimes restorable with <b>get</b> mode.</dd> 
<dt><b>device</b></dt> 
<dd>/dev/fd0 for floppy disk <br/> /dev/sda for hard disk, etc, ...</dd> 
<dt><b>mode</b></dt> 
<dd><b>list</b> : list the content of a node <br/> <b>get</b> : copy a file from the Smaky disk in a local directory</dd> 
<dt><b>node</b></dt> 
<dd>The tree with the file (or folder) for <b>get</b> or <b>list</b>. <br/> example: foo/bar/toto.text</dd> 
<dt><b>path</b></dt> 
<dd>You can specify a path to save the file (with <b>get</b> mode).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Mathieu Schroeter &lt;mathieu@schroetersa.ch&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>mathieu@schroetersa.ch</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 Mathieu Schroeter</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

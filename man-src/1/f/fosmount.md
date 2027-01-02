---
title: "fosmount(1)"
name: "fosmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fosmount/"
description: "fosmount – FOS mounter for fuse"
---

<p>fosmount – FOS mounter for fuse</p> <h2>SYNOPSIS</h2>
<pre><code>fosmount [options] device mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>FUSE extension for a read-only access on Smaky FOS.</p>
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
<dd>Turn ON the FOS logger, fosmount will not be detached of the terminal.</dd> 
<dt><b>-d</b> <b>--fuse-debugger</b></dt> 
<dd>Turn ON the FUSE debugger, fosmount will not be detached of the terminal.</dd> 
<dt><b>-i</b> <b>--image-pbm</b></dt> 
<dd>Convert on the fly .IMAGE to .PBM (portable bitmap format).</dd> 
<dt><b>-j</b> <b>--image-xpm</b></dt> 
<dd>Convert on the fly .COLOR to .XPM (X Pixmap version 2).</dd> 
<dt><b>device</b></dt> 
<dd>/dev/fd0 for floppy disk <br/> /dev/sda for hard disk, etc, ...</dd> 
<dt><b>mountpoint</b></dt> 
<dd>Mount point for the FOS, like /mnt/smaky.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Mathieu Schroeter &lt;mathieu@schroetersa.ch&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>mathieu@schroetersa.ch</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2010 Mathieu Schroeter</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

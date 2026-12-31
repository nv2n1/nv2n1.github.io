---
title: "mkcp(8)"
name: "mkcp"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkcp/"
description: "mkcp – make a NILFS2 checkpoint"
---

<p>mkcp – make a NILFS2 checkpoint</p> <h2>SYNOPSIS</h2>
<pre><code>mkcp [options] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkcp</b> is a utility for making a checkpoint or snapshot for the NILFS2 file system found in <i>device</i>. When <i>device</i> is omitted, it tries to find a NILFS2 file system from <i>/proc/mounts</i>.</p>
<p>This command is valid only for mounted NILFS2 file systems, and will fail if the <i>device</i> has no active mounts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--snapshot</b></dt> 
<dd>Create a snapshot.</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print the checkpoint number when successfully created.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Koji Sato</p> <h2>AVAILABILITY</h2>
<p><b>mkcp</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1), <b><a href="/docs/linux/man/8-chcp/">chcp</a></b>(8), <b><a href="/docs/linux/man/8-rmcp/">rmcp</a></b>(8), <b>nilfs-tune</b>(8).</p>

---
title: "rmcp(8)"
name: "rmcp"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rmcp/"
description: "rmcp – remove NILFS2 checkpoints"
---

<p>rmcp – remove NILFS2 checkpoints</p> <h2>SYNOPSIS</h2>
<pre><code>rmcp [options] [device] checkpoint-range ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rmcp</b> is a utility for removing checkpoints from the NILFS2 file system found in <i>device</i>. The checkpoints which user wants to remove are specified with one or more <i>checkpoint-ranges</i>. When <i>device</i> is omitted, rmcp tries to find a NILFS2 file system from <i>/proc/mounts</i>.</p>
<p>The <i>checkpoint-range</i> must be provided with one or two integers in one of the following way:</p>
<dl> 
<dt><b>cno</b></dt> 
<dd>single checkpoint number</dd> 
<dt><b>start..end</b></dt> 
<dd>every checkpoint number between <b>start</b> and <b>end</b></dd> 
<dt><b>..end</b></dt> 
<dd>every checkpoint number equal or younger than <b>end</b></dd> 
<dt><b>start..</b></dt> 
<dd>every checkpoint number equal or greater than <b>start</b></dd>
</dl>
<p>This command is valid only for mounted NILFS2 file systems, and will fail if the <i>device</i> has no active mounts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Ignore snapshots or nonexistent checkpoints.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Prompt before any removal.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Koji Sato, Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>rmcp</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1), <b><a href="/docs/linux/man/8-mkcp/">mkcp</a></b>(8), <b><a href="/docs/linux/man/8-chcp/">chcp</a></b>(8), <b>nilfs-tune</b>(8).</p>

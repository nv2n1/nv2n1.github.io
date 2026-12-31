---

title: "lscp(1)"
name: "lscp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lscp/"
description: "lscp – list NILFS2 checkpoints"
---

<p>lscp – list NILFS2 checkpoints</p> <h2>SYNOPSIS</h2>
<pre><code>lscp [options] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>lscp</b> is a utility for displaying checkpoints or snapshots of the NILFS2 file system found in <i>device</i>. When <i>device</i> is omitted, <i>/proc/mounts</i> is examined to find a NILFS2 file system.</p>
<p>This command will fail if the <i>device</i> has no active mounts of a NILFS2 file system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Do not hide minor checkpoints.</dd> 
<dt><b>-b</b>, <b>--show-block-count</b></dt> 
<dd>Show number of used blocks instead of appended blocks. This is the default mode.</dd> 
<dt><b>-g</b>, <b>--show-increment</b></dt> 
<dd>Show number of appended blocks instead of used blocks.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse order.</dd> 
<dt><b>-s</b>, <b>--snapshot</b></dt> 
<dd>List only snapshots.</dd> 
<dt><b>-i </b><i>index</i>, <b>--index</b>=<i>index</i></dt> 
<dd>Skip <i>index</i> checkpoints (or snapshots) at start of input.</dd> 
<dt><b>-n </b><i>lines</i>, <b>--lines</b>=<i>lines</i></dt> 
<dd>List only <i>lines</i> input checkpoints (or snapshots).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>FIELD DESCRIPTION</h2>
<p>Every line of the <b>lscp</b> output consists of the following seven fields:</p>
<dl> 
<dt><b>CNO</b></dt> 
<dd>Checkpoint number.</dd> 
<dt><b>DATE</b></dt> 
<dd>Creation date.</dd> 
<dt><b>TIME</b></dt> 
<dd>Creation time.</dd> 
<dt><b>MODE</b></dt> 
<dd>Mode of the checkpoint; <b>cp</b> for a plain checkpoint, and <b>ss</b> for a snapshot.</dd> 
<dt><b>FLG</b></dt> 
<dd>Flags on the checkpoint. At present, character ``i'' is printed in the field if the checkpoint was created only by garbage collection, checkpoint mode change, or other change of internal state. Otherwise ``-'' is printed.</dd> 
<dt><b>NBLKINC (optional)</b></dt> 
<dd>Number of blocks appended by the checkpoint. This field is displayed instead of BLKCNT field when <b>-g</b> option is specified.</dd> 
<dt><b>BLKCNT</b></dt> 
<dd>Number of blocks used by the checkpoint.</dd> 
<dt><b>ICNT</b></dt> 
<dd>Number of inodes included in the entire file system at the time specified by the checkpoint.</dd>
</dl> <h2>BUGS</h2>
<p>NILFS2 in Linux kernel version 2.6.38 and earlier does not support the block count (BLKCNT) information.</p> <h2>AUTHOR</h2>
<p>Koji Sato</p> <h2>AVAILABILITY</h2>
<p><b>lscp</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-mkcp/">mkcp</a></b>(8), <b><a href="/docs/linux/man/8-chcp/">chcp</a></b>(8), <b><a href="/docs/linux/man/8-rmcp/">rmcp</a></b>(8), <b>nilfs-tune</b>(8).</p>

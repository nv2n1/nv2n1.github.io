---
title: "nilfs-tune(8)"
name: "nilfs-tune"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs-tune/"
description: "nilfs-tune – adjust tunable file system parameters on NILFS file system"
---

<p>nilfs-tune – adjust tunable file system parameters on NILFS file system</p> <h2>SYNOPSIS</h2>
<pre><code>nilfs-tune [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>nilfs-tune</b> is a utility to modify tunable file system parameters on NILFS2 file system in <i>device</i>.</p>
<p>This command is valid for inactive NILFS2 file systems. Modifying active mounts may cause severe damage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force to modify even the specified file system is mounted.</dd> 
<dt><b>-i <i>interval</i></b></dt> 
<dd>Set the commit interval of segment.</dd> 
<dt><b>-m <i>block-max</i></b></dt> 
<dd>Set the threshold of the data amount of the segment construction.</dd> 
<dt><b>-l</b></dt> 
<dd>List the contents of the file system superblock, including the current values of the parameters that can be set via this program.</dd> 
<dt><b>-L <i>volume-label</i></b></dt> 
<dd>Set the volume label of the file system. NILFS2 file system labels can be at most 80 bytes long. If volume-label is longer than 80 bytes, nilfs-tune will truncate it. The volume label can be used <a href="/docs/linux/man/8-mount/">mount</a>(8) and /etc/fstab(5) (and possibly others) by specifying <b>LABEL</b>=volume-label instead of a block special device name like /dev/sda5.</dd> 
<dt><b>-O</b> [^]<i>feature</i>[,...]</dt> 
<dd>Set or clear the indicated filesystem features (options) in the filesystem. More than one filesystem feature can be cleared or set by separating features with commas. Filesystem features prefixed with a caret character ('^') will be cleared in the filesystem's superblock; filesystem features without a prefix character will be added to the filesystem.</dd>
<dd>The following filesystem feature can be set or cleared using <b>nilfs-tune</b>:</dd></dl> <dl> 
<dt><b>block_count</b></dt> 
<dd>Enable block count per checkpoint. After setting this option, fsck should be run on the filesystem to make the counts right, but no fsck tool is available yet, sorry.</dd>
</dl> <dl> 
<dt><b>-U <i>UUID</i></b></dt> 
<dd>Set the universally unique identifier (UUID) of the file system to UUID. The format of the UUID is a series of hex digits separated by hyphens, like this: &quot;c1b9d5a2-f162-11cf-9ece-0020afc76f16&quot;.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jiro SEKIBA &lt;jir@unicus.jp&gt;</p> <h2>AVAILABILITY</h2>
<p><b>nilfs-tune</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/1-lscp/">lscp</a></b>(1), <b><a href="/docs/linux/man/8-chcp/">chcp</a></b>(8), <b><a href="/docs/linux/man/8-mkcp/">mkcp</a></b>(8), <b><a href="/docs/linux/man/8-rmcp/">rmcp</a></b>(8).</p>

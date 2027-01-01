---
title: "tunefs.ocfs2(8)"
name: "tunefs-ocfs2"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tunefs-ocfs2/"
description: "tunefs.ocfs2 – Change OCFS2 file system parameters."
---

<p>tunefs.ocfs2 – Change <i>OCFS2</i> file system parameters.</p> <h2>SYNOPSIS</h2>
<pre><code>tunefs.ocfs2 [--cloned-volume[=new-label] [--fs-features=list-of-features] [-J journal-options] [-L volume-label] [-N number-of-node-slots] [-Q query-format] [-ipqnSUvVy] [--backup-super] [--list-sparse] device [blocks-count]</code></pre><h2>DESCRIPTION</h2>
<p><b>tunefs.ocfs2(8)</b> is used to adjust <i>OCFS2</i> file system parameters on disk. The tool expects the cluster to be online as it needs to take the appropriate cluster locks to write safely to disk.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--cloned-volume</b>[=<i>new-label]</i></dt> 
<dd>Change the volume UUID (auto-generated) and the label, if provided, of a cloned <i>OCFS2</i> volume. This option does <b>not</b> perform volume cloning. It only changes the UUID and label on a cloned volume so that it can be mounted on the node that has the original volume mounted.  </dd> 
<dt><b>--fs-features=</b><i>[no]sparse...</i></dt> 
<dd>Turn specific file system features on or off. <b>tunefs.ocfs2(8)</b> will attempt to enable or disable the feature list provided. To enable a feature, include it in the list. To disable a feature, prepend <b>no</b> to the name. For a list of feature names, refer to <b>mkfs.ocfs2(8)</b>.  </dd> 
<dt><b>-J, --journal-options</b> <i>options</i></dt> 
<dd>Modify the journal using options specified on the command-line. Journal options are comma separated, and may take an argument using the equals ('=') sign. For a list of possible options, refer to <b>mkfs.ocfs2(8)</b>.  </dd> 
<dt><b>-L, --label</b> <i>volume-label</i></dt> 
<dd>Change the volume label of the file system. Limit the label to under 64 bytes.  </dd> 
<dt><b>-N, --node-slots</b> <i>number-of-node-slots</i></dt> 
<dd>Valid number ranges from 1 to 255. This number specifies the maximum number of nodes that can concurrently mount the partition. Use this to increase or decrease the number of node slots. One reason to decrease could be to release the space consumed by the journals for those slots.  </dd> 
<dt><b>-S, --volume-size</b></dt> 
<dd>Grow the size of the <i>OCFS2</i> file system. If <i>blocks-count</i> is not specified, <b>tunefs.ocfs2(8)</b> extends the volume to the current size of the device.  </dd> 
<dt><b>-Q, --query</b> <i>query-format</i></dt> 
<dd>Query the file system for its attributes like block size, label, etc. Query formats are modified versions of the standard <a href="/docs/linux/man/3-printf/">printf</a>(3) formatting. The format is made up of static strings (which may include standard C character escapes for newlines, tabs, and other special characters) and <a href="/docs/linux/man/3-printf/">printf</a>(3) type formatters. The list of type specifiers is as follows:</dd>
</dl> <dl> 
<dt><b>B</b>	Block size in bytes</dt> 
 
<dt><b>T</b>	Cluster size in bytes</dt> 
 
<dt><b>N</b>	Number of node slots</dt> 
 
<dt><b>R</b>	Root directory block number</dt> 
 
<dt><b>Y</b>	System directory block number</dt> 
 
<dt><b>P</b>	First cluster group block number</dt> 
 
<dt><b>V</b>	Volume label</dt> 
 
<dt><b>U</b>	Volume uuid</dt> 
 
<dt><b>M</b>	Compat flags</dt> 
 
<dt><b>H</b>	Incompat flags</dt> 
 
<dt><b>O</b>	RO Compat flags</dt> 

</dl> 
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode.  </dd> 
<dt><b>-U, --uuid-reset</b>[=<i>new-uuid]</i></dt> 
<dd>Reset the volume UUID of the file system. If not provided, the utility will auto generate it. For custom UUID, specify in either the plain (2A4D1C581FAA42A1A41D26EFC90C1315) or the traditional (2a4d1c58-1faa-42a1-a41d-26efc90c1315) format. Users specifying custom UUIDs must be careful to ensure that no two volumes have the same UUID. <b>If more</b> <b>than one file system were to have the same UUID, one is very likely to encounter erratic</b> <b>behavior, if not, outright file system corruption.</b>  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit.  </dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Always answer Yes in interactive command line.  </dd> 
<dt><b>-n, --no</b></dt> 
<dd>Always answer No in interactive command line.  </dd> 
<dt><b>--backup-super</b></dt> 
<dd>Backs up the superblock to fixed offsets (1G, 4G, 16G, 64G, 256G and 1T) on disk. This option is useful for users to backup the superblock on volumes that the user either explicitly disallowed while formatting, or, used a version of <b>mkfs.ocfs2(8)</b> (1.2.2 or older) that did not provide this facility.  </dd> 
<dt><b>--list-sparse</b></dt> 
<dd>Lists the files having holes. This option is useful when disabling the <i>sparse</i> feature.  </dd> 
<dt><b>--update-cluster-stack</b></dt> 
<dd>Updating on-disk cluster information to match the running cluster. Users looking to update the on-disk cluster stack without starting the new cluster should use the <b>o2cluster(8)</b> utility.  </dd> 
<dt><i>blocks-count</i></dt> 
<dd>During resize, <b>tunefs.ocfs2(8)</b> automatically determines the size of the given device and grows the file system such that it uses all of the available space on the device. This optional argument specifies that the file system should be extended to consume only the given number of file system blocks on the device.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre># tunefs.ocfs2 -Q &quot;UUID = %U\nNumSlots = %N\n&quot; /dev/sda1
UUID = CBB8D5E0C169497C8B52A0FD555C7A3E
NumSlots = 4
</pre>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>

---
title: "mkfs.hfs(8)"
name: "mkfs-hfs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs-hfs/"
description: "newfs_hfs – construct a new HFS Plus file system"
---

<p><code>newfs_hfs</code> – construct a new HFS Plus file system</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>newfs_hfs</code></td> <td>[<code>-N</code>] [<code>-U</code> <var>uid</var>] [<code>-G</code> <var>gid</var>] [<code>-M</code> <var>mask</var>] [<code>-P</code>] [<code>-s</code>] [<code>-b</code> <var>block-size</var>] [<code>-c</code> <var>clump-size-list</var>] [<code>-i</code> <var>first-cnid</var>] [<code>-J</code> <var>[journal-size]</var>] [<code>-n</code> <var>node-size-list</var>] [<code>-v</code> <var>volume-name</var>] <var>special</var></td> </tr>
</table><table> <tr> <td><code>newfs_hfs</code></td> <td><code>-N</code> <var>partition-size</var> [<code>-U</code> <var>uid</var>] [<code>-G</code> <var>gid</var>] [<code>-M</code> <var>mask</var>] [<code>-P</code>] [<code>-h</code> | <code>-w</code>] [<code>-s</code>] [<code>-b</code> <var>block-size</var>] [<code>-c</code> <var>clump-size-list</var>] [<code>-i</code> <var>first-cnid</var>] [<code>-J</code> <var>[journal-size]</var>] [<code>-n</code> <var>node-size-list</var>] [<code>-v</code> <var>volume-name</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Newfs_hfs</code> builds an HFS Plus file system on the specified special device. Before running <code>newfs_hfs</code> the disk should be partitioned using the <i>Disk Utility</i> application or pdisk(8).</p>
<p>The file system default parameters are calculated based on the size of the disk partition. Typically the defaults are reasonable, however <code>newfs_hfs</code> has several options to allow the defaults to be selectively overridden. The options are as follows:</p>
<dl> 
<dt><code>-N</code> <var>[partition-size]</var></dt> 
<dd>Causes the file system parameters to be printed out without really creating the file system. If the argument following the <code>-N</code> starts with a decimal digit, it is assumed to be a partition size. The paritition size may be given in decimal, octal (with leading `0'), or hexadecimal (with leading `0x'). The partition size argument can be specified in 512-byte blocks (with a `b' suffix), petabytes (`p' suffix), terabytes (`t' suffix), gigabytes (`g' suffix), megabytes (`m' suffix), or kilobytes (`k' suffix). All suffixes indicate binary, not decimal, multipliers (e.g., `1k' is 1024 bytes). If no suffix is specified, the value is assumed to be in bytes; if an illegal suffix is specified, it results in a size of 0 bytes. <p>If the partition size is given, then no special device argument shall be provided. If no partition size is given, then the size of the given special device is used instead, and the special device will not be written to.</p> </dd> 
<dt><code>-U</code> <var>uid</var></dt> 
<dd>Set the owner of the file system's root directory to uid.</dd> 
<dt><code>-G</code> <var>gid</var></dt> 
<dd>Set the group of the file system's root directory to gid.</dd> 
<dt><code>-M</code> <var>mask</var></dt> 
<dd>Specify the octal access permissions mask for the file system's root directory.</dd> 
<dt><code>-P</code></dt> 
<dd>Set kHFSContentProtectionBit in the volume's attributes, which will cause the volume to be mounted with the &quot;protect&quot; option if the kernel supports it.</dd> 
<dt><code>-s</code></dt> 
<dd>Creates a case-sensitive HFS Plus filesystem. By default a case-insensitive filesystem is created. Case-sensitive HFS Plus file systems require a Mac OS X version of 10.3 (Darwin 7.0) or later.</dd> 
<dt><code>-b</code> <var>block-size</var></dt> 
<dd>The allocation block size of the file system. The default value is 4096.</dd> 
<dt><code>-c</code> <var>clump-size-list</var></dt> 
<dd>This specifies the <i>clump</i> and/or <i>initial</i> sizes, in allocation blocks, for the various metadata files. <i>Clump</i> sizes are specified with the <code>-c</code> option followed by a comma separated list of the form arg=blocks. <p>Example: -c c=5000,e=500</p> <dl> 
<dt><i>a=blocks</i></dt> 
<dd>Set the attribute file clump size.</dd> 
<dt><i>b=blocks</i></dt> 
<dd>Set the allocation bitmap file clump size.</dd> 
<dt><i>c=blocks</i></dt> 
<dd>Set the catalog file clump size.</dd> 
<dt><i>d=blocks</i></dt> 
<dd>Set the data fork clump size.</dd> 
<dt><i>e=blocks</i></dt> 
<dd>Set the extent overflow file clump size.</dd> 
<dt><i>r=blocks</i></dt> 
<dd>Set the resource fork clump size.</dd> </dl> </dd> 
<dt><code>-i</code> <var>first-cnid</var></dt> 
<dd>This specifies the initial catalog node ID for user files and directories. The default value is 16.</dd> 
<dt><code>-J</code> <var>[journal-size]</var></dt> 
<dd>Creates a journaled HFS+ volume. The default journal size varies, based on the size of the volume. Appending an 'M' to the journal size implies megabytes (i.e. 64M is 64 megabytes). The maximum journal size is 1024 megabytes.</dd> 
<dt><code>-n</code> <var>node-size-list</var></dt> 
<dd>This specifies the b-tree <i>node</i> sizes, in bytes, for the various b-tree files. <i>Node</i> sizes are specified with the <code>-n</code> option followed by a comma separated list of the form arg=bytes. The <i>node</i> size must be a power of two and no larger than 32768 bytes. <p>Example: -n c=8192,e=4096</p> <dl> 
<dt><i>a=bytes</i></dt> 
<dd>Set the attribute b-tree node size.</dd> 
<dt><i>c=bytes</i></dt> 
<dd>Set the catalog b-tree node size.</dd> 
<dt><i>e=bytes</i></dt> 
<dd>Set the extent overflow b-tree node size.</dd> </dl> </dd> 
<dt><code>-v</code> <var>volume-name</var></dt> 
<dd>Volume name (file system name) in ascii or UTF-8 format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mount/">mount</a>(8), pdisk(8)</p> <h2>HISTORY</h2>
<p>The <code>newfs_hfs</code> command appeared in Mac OS X Server 1.0 . As of Mac OS X 10.6, this utility no longer generates HFS standard file systems.</p>

---
title: "xfs_rtcp(8)"
name: "xfs_rtcp"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_rtcp/"
description: "xfs_rtcp – XFS realtime copy command"
---

<p>xfs_rtcp – XFS realtime copy command</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_rtcp [ -e extsize ] [ -p ]
    source ... target
  
  xfs_rtcp -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_rtcp</b> copies a file to the realtime partition on an XFS filesystem. If there is more than one <i>source</i> and <i>target</i>, the final argument (the <i>target</i>) must be a directory which already exists.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b><i> extsize</i></dt> 
<dd>Sets the extent size of the destination realtime file.</dd> 
<dt><b>-p</b></dt> 
<dd>Use if the size of the source file is not an even multiple of the block size of the destination filesystem. When <b>-p</b> is specified <b>xfs_rtcp</b> will pad the destination file to a size which is an even multiple of the filesystem block size. This is necessary since the realtime file is created using direct I/O and the minimum I/O is the filesystem block size.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), <b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p> <h2>CAVEATS</h2>
<p>Currently, realtime partitions are not supported under the Linux version of XFS, and use of a realtime partition <b>WILL CAUSE CORRUPTION</b> on the data partition. As such, this command is made available for curious <b>DEVELOPERS ONLY</b> at this point in time.</p>

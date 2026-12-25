---
title: "xfs_mkfile(8)"
name: "xfs_mkfile"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_mkfile/"
description: "xfs_mkfile – create an XFS file"
---

<p>xfs_mkfile – create an XFS file</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_mkfile [ -v ] [ -n ] [ -p ]
    size[k|b|m|g] filename ...
  
  xfs_mkfile -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_mkfile</b> creates one or more files. The file is padded with zeroes by default. The default size is in bytes, but it can be flagged as kilobytes, blocks, megabytes, or gigabytes with the <b>k</b>, <b>b</b>, <b>m</b>, or <b>g</b> suffixes, respectively.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose. Report the names and sizes of created files.</dd> 
<dt><b>-n</b></dt> 
<dd>No bytes. Create a holey file - that is, do not write out any data, just seek to end of file and write a block.</dd> 
<dt><b>-p</b></dt> 
<dd>Preallocate. The file is preallocated, then overwritten with zeroes, then truncated to the desired size.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>

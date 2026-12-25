---
title: "xfs_protofile(8)"
name: "xfs_protofile"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_protofile/"
description: "xfs_protofile – create a protofile for use with mkfs.xfs"
---

<p>xfs_protofile – create a protofile for use with mkfs.xfs</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_protofile path [ paths... ]
  
  xfs_protofile -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_protofile</b> walks a directory tree to generate a protofile. The protofile format is specified in the <b>mkfs.xfs</b>(8) manual page and is derived from 3rd edition Unix.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>Create protofile directives to copy this path into the root directory. If the path is a directory, protofile directives will be emitted to replicate the entire subtree as a subtree of the root directory. If the path is a not a directory, protofile directives will be emitted to create the file as an entry in the root directory. The first path must resolve to a directory.  </dd>
</dl> <h2>BUGS</h2>
<p>Filenames cannot contain spaces. Extended attributes are not copied into the filesystem.</p>

---
title: "fsxfsinfo(1)"
name: "fsxfsinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsxfsinfo/"
description: "fsxfsinfo – determines information about a X File System (XFS) volume"
---

<p><code>fsxfsinfo</code> – determines information about a X File System (XFS) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsxfsinfo</code></td> <td>[<code>-B</code> <var>bodyfile</var>] [<code>-E</code> <var>inode_number</var>] [<code>-F</code> <var>path</var>] [<code>-o</code> <var>offset</var>] [<code>-dhHvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsxfsinfo</code> is a utility to determine information about a X File System (XFS) volume</p>
<p><code>fsxfsinfo</code> is part of the <code>libfsxfs</code> package. <code>libfsxfs</code> is a library to access the X File System (XFS) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code> <var>bodyfile</var></dt> 
<dd>output file system information as a bodyfile</dd> 
<dt><code>-d</code></dt> 
<dd>calculate a MD5 hash of a file entry to include in the bodyfile</dd> 
<dt><code>-E</code> <var>inode_number</var></dt> 
<dd>show information about a specific inode or &quot;all&quot;</dd> 
<dt><code>-F</code> <var>path</var></dt> 
<dd>show information about a specific file entry path</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-H</code></dt> 
<dd>shows the file system hierarchy</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># fsxfsinfo xfs.raw
fsxfsinfo 20220728

X File System information:

Volume information:
        Format version                  : 5
        Label                           : xfs_test

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfsxfs/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2022, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

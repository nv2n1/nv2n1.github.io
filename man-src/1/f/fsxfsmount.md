---
title: "fsxfsmount(1)"
name: "fsxfsmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsxfsmount/"
description: "fsxfsmount – mounts a X File System (XFS) volume"
---

<p><code>fsxfsmount</code> – mounts a X File System (XFS) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsxfsmount</code></td> <td>[<code>-o</code> <var>offset</var>] [<code>-hvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsxfsmount</code> is a utility to mount a X File System (XFS) volume</p>
<p><code>fsxfsmount</code> is part of the <code>libfsxfs</code> package. <code>libfsxfs</code> is a library to access the X File System (XFS) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset in bytes</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-X</code> <var>extended_options</var></dt> 
<dd>extended options to pass to sub system</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># fsxfsmount /dev/sda1
fsxfsmount 20210729

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfsxfs/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>fsxfsinfo(1)</p>

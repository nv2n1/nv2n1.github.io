---
title: "fshfsmount(1)"
name: "fshfsmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fshfsmount/"
description: "fshfsmount – mounts a Hierarchical File System (HFS) volume"
---

<p><code>fshfsmount</code> – mounts a Hierarchical File System (HFS) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fshfsmount</code></td> <td>[<code>-o</code> <var>offset</var>] [<code>-hvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fshfsmount</code> is a utility to mount a Hierarchical File System (HFS) volume</p>
<p><code>fshfsmount</code> is part of the <code>libfshfs</code> package. <code>libfshfs</code> is a library to access the Hierarchical File System (HFS) format</p>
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
<p>None</p> <h2>EXAMPLES</h2> <pre># fshfsmount /dev/sda1
fshfsmount 20210729

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfshfs/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>fshfsinfo(1)</p>

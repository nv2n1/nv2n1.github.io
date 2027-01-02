---
title: "fsextmount(1)"
name: "fsextmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsextmount/"
description: "fsextmount – mounts an Extended File System (ext) volume"
---

<p><code>fsextmount</code> – mounts an Extended File System (ext) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsextmount</code></td> <td>[<code>-o</code> <var>offset</var>] [<code>-hvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsextmount</code> is a utility to mount an Extended File System (ext) volume</p>
<p><code>fsextmount</code> is part of the <code>libfsext</code> package. <code>libfsext</code> is a library to access the Extended File System (ext) format</p>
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
<p>None</p> <h2>EXAMPLES</h2> <pre># fsextmount /dev/sda1
fsextmount 20210729

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfsext/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>fsextinfo(1)</p>

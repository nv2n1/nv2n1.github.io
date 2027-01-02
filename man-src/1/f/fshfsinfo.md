---
title: "fshfsinfo(1)"
name: "fshfsinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fshfsinfo/"
description: "fshfsinfo – determines information about a Hierarchical File System (HFS) volume"
---

<p><code>fshfsinfo</code> – determines information about a Hierarchical File System (HFS) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fshfsinfo</code></td> <td>[<code>-B</code> <var>bodyfile</var>] [<code>-E</code> <var>identifier</var>] [<code>-F</code> <var>path</var>] [<code>-o</code> <var>offset</var>] [<code>-dhHvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fshfsinfo</code> is a utility to determine information about a Hierarchical File System (HFS) volume</p>
<p><code>fshfsinfo</code> is part of the <code>libfshfs</code> package. <code>libfshfs</code> is a library to access the Hierarchical File System (HFS) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code> <var>bodyfile</var></dt> 
<dd>output file system information as a bodyfile</dd> 
<dt><code>-d</code></dt> 
<dd>calculate a MD5 hash of a file entry to include in the bodyfile</dd> 
<dt><code>-E</code> <var>identifier</var></dt> 
<dd>show information about a specific file system entry or &quot;all&quot;</dd> 
<dt><code>-f</code> <var>file_system_index</var></dt> 
<dd>show information about a specific file system or &quot;all&quot;</dd> 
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
<p>None</p> <h2>EXAMPLES</h2> <pre># fshfsinfo hfsplus.raw
fshfsinfo 20220727

Hierarchical File System information:

Volume information:
        Name                            : hfsplus_test

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfshfs/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009-2022, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

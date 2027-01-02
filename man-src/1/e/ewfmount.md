---
title: "ewfmount(1)"
name: "ewfmount"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfmount/"
description: "ewfmount – mount data stored in EWF files"
---

<p><code>ewfmount</code> – mount data stored in EWF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfmount</code></td> <td>[<code>-f</code> <var>format</var>] [<code>-X</code> <var>extended_options</var>] [<code>-hvV</code>] <var>ewf_files</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfmount</code> is a utility to mount data stored in EWF files.</p>
<p><code>ewfmount</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>ewf_files</var> the first or the entire set of EWF segment files <var>mount_point</var> the directory to serve as mount point</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>specify the input format, options: raw (default), files (restricted to logical volume files)</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-X</code> <var>extended_options</var></dt> 
<dd>extended options to pass to sub system</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># ewfmount floppy.E01 floppy/
ewfmount 20110918

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfacquirestream(1), ewfexport(1), ewfinfo(1), ewfrecover(1), ewfverify(1)</p>

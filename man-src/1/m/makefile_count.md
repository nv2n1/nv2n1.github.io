---
title: "makefile_count(1)"
name: "makefile_count"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makefile_count/"
description: "generic_count – count physical lines of code, given a comment marker"
---

<p>generic_count – count physical lines of code, given a comment marker</p> <h2>SYNOPSIS</h2>
<pre><code>generic_count commentstart [ --f file ] files...</code></pre><h2>DESCRIPTION</h2>
<p>This is a trivial/naive program for scripts used for sloccount toolsuite. This manpage is used for all the scripts using <b>generic_count</b> (currently: <b>ada_count,</b> <b>awk_count,</b> <b>csh_count,</b> <b>erlang_count,</b> <b>exp_count,</b> <b>lisp_count,</b> <b>makefile_count,</b> <b>ruby_count,</b> <b>sed_count,</b> <b>sh_count,</b> <b>tcl_count</b> )</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>commentstart</i></dt> 
<dd>String that begins a comment (continuing until end-of-line).  </dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>File with a list of files to count (if &quot;-&quot;, read list from stdin). It can coexist with a list of files on command line.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <a href="/docs/linux/man/1-sloccount/">sloccount</a>(1) for additional details about SLOCCount suite.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Sandro Tosi &lt;matrixhasu@gmail.com&gt;, for the Debian project (but may be used by others)</p>

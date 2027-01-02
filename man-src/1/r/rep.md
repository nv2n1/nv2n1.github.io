---
title: "rep(1)"
name: "rep"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rep/"
description: "rep – Librep Interpreter"
---

<p>rep – Librep Interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>rep [ options ][ FILE [ SCRIPT-OPTIONS .. ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rep</b> is the `librep' interpreter, a dialect of Lisp.</p>
<p>Unless the batch mode is specified, it enters the interactive mode. Read <b>Info</b> for the details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>FILE</b></dt> 
<dd>load the Lisp file <i>FILE</i> (implies --batch)</dd> 
<dt><b>SCRIPT-OPTIONS</b></dt> 
<dd>Passed to Lisp via <i>command-line-args</i> variable.</dd> 
<dt><b>--batch</b></dt> 
<dd>Batch mode: process options and exit.</dd> 
<dt><b>--interp</b></dt> 
<dd>Interpreted mode: don't load compile Lisp files.</dd> 
<dt><b>-f </b><i>FUNCTION</i><b> --call </b><i>FUNCTION</i><b></b></dt> 
<dd>Call the Lisp function <i>FUNCTION</i>.</dd> 
<dt><b>-l </b><i>FILE</i><b> --load </b><i>FILE</i><b></b></dt> 
<dd>Load the file of Lisp forms called <i>FILE</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version details.</dd> 
<dt><b>--no-rc</b></dt> 
<dd>Don't load rc or site-init files.</dd> 
<dt><b>-q --quit</b></dt> 
<dd>Terminate the interpreter process.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>John</i> <i>Harper</i> available via the <b>Info</b> system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat &lt;marillat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>

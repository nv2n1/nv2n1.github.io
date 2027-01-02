---
title: "pt2to3(1)"
name: "pt2to3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pt2to3/"
description: "pt2to3 – PyTables 2.x -> 3.x API transition tool."
---

<p>pt2to3 – PyTables 2.x -&gt; 3.x API transition tool.</p> <h2>SYNOPSIS</h2>
<pre><code>pt2to3 [ OPTIONS ] filename</code></pre><h2>DESCRIPTION</h2>
<p>This tool displays to standard out, so it is common to pipe this to another file: $ pt2to3 oldfile.py &gt; newfile.py.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-r, --reverse</b></dt> 
<dd>Reverts changes, going from 3.x -&gt; 2.x.</dd> 
<dt><b>-p, --no-ignore-previous</b></dt> 
<dd>Ignores previous_api() calls.</dd> 
<dt><b>-o OUTPUT</b></dt> 
<dd>Output file to write to..</dd> 
<dt><b>-i, --inplace</b></dt> 
<dd>Overwrites the file in-place.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help on usage.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ptrepack</b>(1),<b>ptdump</b>(1). <br/> These utilities are documented fully by <i>PyTables user's manual</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;.</p>

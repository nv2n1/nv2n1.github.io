---
title: "runtexfile(1)"
name: "runtexfile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runtexfile/"
description: "runtexfile – running a LaTeX document and get the command sequence from the document itself"
---

<p>runtexfile – running a LaTeX document and get the command sequence from the document itself</p> <h2>SYNOPSIS</h2>
<pre><code>runtexfile [options] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command parses comment lines in a latex document which start with %! HV and executes the following commands. For example %! HV lualatex --shell-escape In this case the &lt;filename&gt; given by the script will be used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h,--help</dt> 
<dd>obvious ... :-)</dd> 
<dt>-V,--version</dt> 
<dd>obvious ... :-)</dd> 
<dt>-v,--verbose</dt> 
<dd>Give more informations into a log file</dd> 
<dt>&lt;filename&gt;</dt> 
<dd>Must be the name of the main LaTeX document without the extension if it is .tex.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ runtexfile test2</p>
<p>runs the testfile test2.tex</p>

<pre>voss&gt;examples:$ runtexfile test2
runtexfile version 0.02
Main file: test2
Filename = test2
running: lualatex --interaction=nonstopmode --shell-escape test2
Filename = test2
running: biber  test2
Filename = test2
running: lualatex --interaction=nonstopmode --shell-escape test2
Filename = test2
running: xindex  test2
Special filename = test2.vwx
running: xindex  --config DIN2 -l DE -o test2.vwd test2.vwx
Special filename = test2.dbx
running: xindex  --config DIN2 -l DE -o test2.dbd test2.dbx
Filename = test2
running: lualatex --interaction=nonstopmode --shell-escape test2
Filename = test2
running: lualatex --interaction=nonstopmode --shell-escape test2
</pre>

 <h2>See also</h2>
<p>See runtexfile-doc.pdf for more details</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Herbert Voß (hvoss@tug.org)</p> <h2>LICENSE</h2>
<p>Permission is granted to copy, distribute and/or modify this software under the terms of the LaTeX Project Public License, version 1.3.</p>

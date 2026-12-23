---
title: "gprofng-display-src(1)"
name: "gprofng-display-src"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng-display-src/"
description: "gprofng-display-src – Display source code and optionally disassembly of the target object"
---

<p>gprofng-display-src – Display source code and optionally disassembly of the target object</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng display src [option(s)]
  target-file</code></pre><h2>DESCRIPTION</h2>
<p>Display the source code listing, or source code interleaved with disassembly code, as extracted from the target file (an executable, shared object, object file, or a Java .class file).</p>
<p>For example, this command displays the source code and disassembly listing for a function called <b>mxv_core</b> that is part of object file <b>mxv.o</b>:</p>

<pre>        $ gprofng display src -disasm mxv_core mxv.o
</pre>
<p>To list the source code and disassembly for all the functions in this file, use the following command:</p>

<pre>        $ gprofng display src -disasm all -1 mxv.o
</pre>
<p>The <i>target-file</i> is the name of an executable, a shared object, an object file (.o), or a Java .class file.</p>
<p>If no options are given, the source code listing of the <i>target-file</i> is shown. This is equivalent to <b>-source all -1</b>. If this information is not available, a message to this extent is printed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-functions</b></dt> 
<dd>List all the functions from the given object.</dd> 
<dt><b>-source</b> <i>item</i><b> </b><i>tag</i></dt> 
<dd>Show the source code for <i>item</i> in <i>target-file</i>. The <i>tag</i> is used to differentiate in case there are multiple occurences with the same name. See the <b>NOTES</b> section for the definition of <i>item</i> and <i>tag</i>.</dd> 
<dt><b>-disasm</b> <i>item</i><b> </b><i>tag</i></dt> 
<dd>Include the disassembly in the source listing. The default listing does not include the disassembly. If the source code is not available, show a listing of the disassembly only. See the <b>NOTES</b> section for the definition of <i>item</i> and <i>tag</i>.</dd> 
<dt><b>-outfile</b> <i>filename</i></dt> 
<dd>Write results to file <i>filename</i>. A dash (-) writes to stdout. This is also the default. Note that this option only affects those options included to the right of the option.</dd>
</dl> <h2>NOTES</h2>
<p>Use <i>item</i> to specify the name of a function, or of a source or object file that was used to build the executable, or shared object.</p>
<p>The <i>tag</i> is an index used to determine which item is being referred to when multiple functions have the same name. It is required, but will be ignored if not necessary to resolve the function.</p>
<p>The <i>item</i> may also be specified in the form <b>function`file`</b>, in which case the source or disassembly of the named function in the source context of the named file will be used.</p>
<p>The special <i>item</i> and <i>tag</i> combination <b>all -1</b>, is used to indicate generating the source, or disassembly, for all functions in the <i>target-file</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng/">gprofng</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-archive/">gprofng-archive</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-collect-app/">gprofng-collect-app</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-html/">gprofng-display-html</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-text/">gprofng-display-text</a></b>(1)</p>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>

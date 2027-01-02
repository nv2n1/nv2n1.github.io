---
title: "cxref-cpp-configure(1)"
name: "cxref-cpp-configure"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxref-cpp-configure/"
description: "cxref-cpp-configure – A program to generate the cxref-cpp.defines file for cxref-cpp."
---

<p>cxref-cpp-configure – A program to generate the cxref-cpp.defines file for cxref-cpp.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cxref-cpp-configure [-o output] cc</code></pre><h2>DESCRIPTION</h2>
<p>The cxref-cpp program will take on the personality of the installed version of gcc so that the gcc header files can be parsed. This means that it includes the same default include directory paths and macro definitions. The file that contains these definitions is called cxref-cpp.defines and is installed by the cxref-cpp-configure program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>output</dt> 
<dd>Specifies the name of the output file (default is to use the compiled in file name).</dd> 
<dt><b>cc</b></dt> 
<dd>The name of the C compiler executable that cxref-cpp should pretend to be.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cxref/">cxref</a>(1), cxref-cpp(1)</p>

---

title: "cgcc(1)"
name: "cgcc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgcc/"
description: "cgcc – Compiler wrapper to run Sparse after compiling"
---

<p>cgcc – Compiler wrapper to run Sparse after compiling</p> <h2>SYNOPSIS</h2>
<pre><code>cgcc [SPARSE OPTIONS]... [COMPILER OPTIONS]... [INPUT FILES]...
make CC=cgcc</code></pre><h2>DESCRIPTION</h2>
<p><b>cgcc</b> provides a wrapper around a C compiler (<b>cc</b> by default) which also invokes the Sparse static analysis tool.</p>
<p><b>cgcc</b> accepts all Sparse command-line options, such as warning options, and passes all other options through to the compiler.</p>
<p>By providing the same interface as the C compiler, <b>cgcc</b> allows projects to run Sparse as part of their build without modifying their build system, by using <b>cgcc</b> as the compiler. For many projects, setting <b>CC=cgcc</b> on the <b>make</b> command-line will work.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>REAL_CC</b></dt> 
<dd>If set, <b>cgcc</b> will use this as the compiler to invoke, rather than the default <b>cc</b>.</dd> 
<dt><b>CHECK</b></dt> 
<dd>If set, <b>cgcc</b> will use this as the Sparse program to invoke, rather than the default <b>sparse</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sparse/">sparse</a></b>(1)</p>

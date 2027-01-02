---
title: "publib(3)"
name: "publib"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publib/"
description: "publib – introduction to publib"
---

<p>publib – introduction to publib</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>publib</i> is a library of C functions that are useful in many of programs. It is an extension to the Standard C library (as defined by the ISO/ANSI C standard 9899-1990). To use the functions in publib, #include &lt;publib.h&gt; and link with the libpub.a library (adding -lpub at the end of the link command should work, if the library has been installed properly).</p>
<p>The library provides functions for</p>

<pre>string and memory area manipulation
memory allocation
I/O
comparison functions for qsort, bsearch, and others
expression evaluation

</pre> <h2>AUTHOR</h2>
<p>Publib was originally written by Lars Wirzenius. It is now maintained by Antti-Juhani Kaijanaho (antti-juhani@kaijanaho.fi).</p>

---

title: "ecl-config(1)"
name: "ecl-config"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecl-config/"
description: "ecl-config – Embeddable Common Lisp configuration query"
---

<p>ecl-config – Embeddable Common Lisp configuration query</p> <h2>SYNOPSIS</h2>
<pre><code>ecl-config [-cflags] [-libs] [-ldflags] [ LIBS]</code></pre><h2>DESCRIPTION</h2>
<p>ecl-config will return through the standard output the set of compiler or linker flags needed to build applications that embed ecl.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cflags</b></dt> 
<dd>Output the flags required to compile a C/C++ file.</dd> 
<dt><b>-libs</b></dt> 
 
<dt><b>-ldflags</b></dt> 
<dd>Return the linker flags required to build a C/C++ application or shared library.</dd> 
<dt><b>LIBS</b></dt> 
<dd>When also using <b>-ldflags</b> also add the cmp (compiler) library.</dd>
</dl> <h2>BUGS</h2>
<p>Probably some. Report them!</p>

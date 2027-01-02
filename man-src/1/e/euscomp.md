---
title: "euscomp(1)"
name: "euscomp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euscomp/"
description: "eus – EusLisp"
---

<p>eus – EusLisp</p> <h2>SYNOPSIS</h2>
<pre><code>eus [start-up-files]
euscomp [-V] [-O] [-O0123] filename ...
eusx
eusgl
eusmpi</code></pre><h2>DESCRIPTION</h2>
<p>EusLisp is an object-based implementation of CommonLisp with geometric modeling facilities. Eus is the basic and lightest euslisp. Euscomp is the EusLisp compiler, which is symbolically linked to eus. Each of eusx, eusxview and eusview has the window interface with Xlib, xview toolkit, or sunview library respectively.</p>

 <h2>FILES</h2>
<p>Source programs should be stored under /usr/share/src/eus on a file-server. For each installation on many machine architectures, machine:/usr/local/eus should be provided. Source programs can be referenced through symbolic links from this directory. The name of this installation directory is held in *eusdir* variable in EusLisp and referenced by <b>load</b>.</p>

<pre>*eusdir*/bin/	architecture (and OS) dependent executables
*eusdir*/lisp/c/	EusLisp kernel sources
*eusdir*/lisp/l/	EusLisp functions defined in EusLisp
*eusdir*/lisp/comp/	the compiler
*eusdir*/lisp/xwindow/	Xlib interface
*eusdir*/lisp/tool/	miscellaneous programs
*eusdir*/lib/clib/	library sources coded in C
*eusdir*/lib/llib/	library sources including geometric modeler
*eusdir*/lib/demo/	demonstration programs
*eusdir*/contrib/bench/	benchmark programs
*eusdir*/contrib/pprolog/	portable prolog
*eusdir*/contrib/ops5/	ops5 production system
*eusdir*/doc/	documents including reference manual in latex
</pre> <h2>SEE ALSO</h2>
<p>Object-Based Robot Programming System EusLisp, Reference Manual</p>
 <h2>BUGS</h2>
<p>Hid and hidd cannot draw lines for intersecting bodies.</p>

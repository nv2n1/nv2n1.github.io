---
title: "critcl(3)"
name: "critcl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl/"
description: "critcl – Introduction To CriTcl"
---

<p>critcl – Introduction To CriTcl</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>Adding C code to <i>Tcl</i> [http://core.tcl-lang.org/tcl]/<i>Tk</i> [http://core.tcl-lang.org/tk] has never been easier.</p>
<p>Improve performance by rewriting the performance bottlenecks in C.</p>
<p>Import the functionality of shared libraries into Tcl scripts.</p> <h2>HISTORY &amp; MOTIVATION</h2>
<p><i>CriTcl</i> started life as an experiment by <i>Jean-Claude Wippler</i> and was a self-contained Tcl package to build C code into a Tcl/Tk extension on the fly. It was somewhat inspired by Brian Ingerson's <i>Inline</i> for <i>Perl</i>, but is considerably more lightweight.</p>
<p>It is for the last 5% to 10% when pure Tcl, which does go a long way, is not sufficient anymore. I.e. for</p>
<dl> 
<dt>[1]</dt> 
<dd>when the last bits of performance are needed,</dd> 
<dt>[2]</dt> 
<dd>access to 3rd party libraries,</dd> 
<dt>[3]</dt> 
<dd>hiding critical pieces of your library or application, and</dd> 
<dt>[4]</dt> 
<dd>simply needing features provided only by C.</dd>
</dl> <h2>OVERVIEW</h2>
<p>To make the reader's topics of interest easy to find this documentation is roughly organized by <i>Quadrants</i> [https://documentation.divio.com/], i.e.</p> <pre>            | Study           | Work
----------- + --------------- + -----------------
Practical   | <b>Tutorials</b>       | <b>How-To Guides</b>
            | (Learning)      | (Problem solving)
----------- + --------------- + -----------------
Theoretical | <b>Explanations</b>    | <b>References</b>
            | (Understanding) | (Knowledge)
</pre><p><i>Note</i>: At this point in time the documentation consists mainly of references, and a few how-to guides. Tutorials and Explanations are in need of expansion, this is planned.</p><h2>KNOWN USERS</h2>
<ul> <li><i>AnKH</i> [https://core.tcl-lang.org/akupries/ankh]</li> <li><i>TclYAML</i> [https://core.tcl.tk/akupries/tclyaml]</li> <li><i>Linenoise</i> [https://github.com/andreas-kupries/tcl-linenoise]</li> <li><i>KineTcl</i> [https://core.tcl.tk/akupries/kinetcl]</li> <li><i>Inotify</i> [https://chiselapp.com/user/andreas_kupries/repository/inotify]</li> <li><i>TclMarpa</i> [https://core.tcl.tk/akupries/marpa]</li> <li><i>CRIMP</i> [https://core.tcl.tk/akupries/crimp]</li>
</ul> <h2>TUTORIALS - PRACTICAL STUDY - TO LEARN</h2>
<p>This section is currently empty.</p> <h2>EXPLANATIONS - THEORETICAL KNOWLEDGE - TO UNDERSTAND</h2>
<p>This section is currently empty.</p> <h2>HOW-TO GUIDES - PRACTICAL WORK - TO SOLVE PROBLEMS</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>How To Get The CriTcl Sources</i>.</dd> 
<dt>[2]</dt> 
<dd><i>How To Install CriTcl</i>.</dd> 
<dt>[3]</dt> 
<dd><i>How To Use CriTcl</i> - A light introduction through examples.</dd> 
<dt>[4]</dt> 
<dd><i>NEW</i>: <i>How To Adapt Critcl Packages for Tcl 9</i>.</dd>
</dl> <h2>REFERENCES - THEORETICAL WORK - TO GAIN KNOWLEGDE</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>The CriTcl License</i></dd> 
<dt>[2]</dt> 
<dd><i>CriTcl Releases &amp; Changes</i></dd> 
<dt>[3]</dt> 
<dd><i>CriTcl Application Reference</i></dd> 
<dt>[4]</dt> 
<dd><i>CriTcl Package Reference</i></dd> 
<dt>[5]</dt> 
<dd><i>CriTcl cproc Type Reference</i></dd> 
<dt>[6]</dt> 
<dd><i>CriTcl - Utilities</i></dd> 
<dt>[7]</dt> 
<dd><i>CriTcl - C-level Utilities</i></dd> 
<dt>[8]</dt> 
<dd><i>CriTcl - C-level Callback Utilities</i></dd> 
<dt>[9]</dt> 
<dd><i>CriTcl - Wrap Support - String/Integer mapping</i></dd> 
<dt>[10]</dt> 
<dd><i>CriTcl - Wrap Support - Bitset en- and decoding</i></dd> 
<dt>[11]</dt> 
<dd><i>CriTcl - Wrap Support - Enum en- and decoding</i></dd> 
<dt>[12]</dt> 
<dd><i>CriTcl - Code Gen - Constant string pools</i></dd> 
<dt>[13]</dt> 
<dd><i>CriTcl - Code Gen - Tcl Interp Associations</i></dd> 
<dt>[14]</dt> 
<dd><i>CriTcl - Code Gen - C Classes</i></dd> 
<dt>[15]</dt> 
<dd><i>CriTcl Application Package Reference</i></dd> 
<dt>[16]</dt> 
<dd><i>Guide To The CriTcl Internals</i></dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>

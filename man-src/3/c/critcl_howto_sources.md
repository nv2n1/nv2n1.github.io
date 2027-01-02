---
title: "critcl_howto_sources(3)"
name: "critcl_howto_sources"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_howto_sources/"
description: "critcl_howto_sources – How To Get The CriTcl Sources"
---

<p>critcl_howto_sources – How To Get The CriTcl Sources</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>The sources for <i>CriTcl</i> are retrieved in two easy steps:</p>
<dl> 
<dt>[1]</dt> 
<dd><b>Install the Git Source Code Manager</b></dd> 
<dt>[2]</dt> 
<dd><b>Retrieve The Sources</b></dd>
</dl>
<p>It is now possible to follow the instructions on <i>How To Install CriTcl</i>.</p> <h2>INSTALL THE GIT SOURCE CODE MANAGER</h2>
<p><i>CriTcl</i>'s sources are managed by the popular <i>Git SCM</i> [http://www.git-scm.com].</p>
<p>Binaries of clients for popular platforms can be found at the <i>download page</i> [https://git-scm.com/downloads].</p>
<p>See also if your operating system's package manager provides clients and associated tools for installation. If so, follow the instructions for the installation of such packages on your system.</p> <h2>RETRIEVE THE SOURCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Choose a directory for the sources, and make it the working directory.</dd> 
<dt>[2]</dt> 
<dd>Invoke the command</dd>
</dl> <pre>git clone <i>http://andreas-kupries.github.io/critcl</i>
</pre> <dl> 
<dt>[3]</dt> 
<dd>The working directory now contains a sub-directory &quot;<i>critcl</i>&quot; holding the sources of <i>CriTcl</i>.</dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>

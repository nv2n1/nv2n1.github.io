---
title: "critcl_util(3)"
name: "critcl_util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_util/"
description: "critcl::util – CriTcl – Utilities"
---

<p>critcl::util – CriTcl - Utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl ?3.2?</p><p>package require critcl::util ?1.2?</p><p>::critcl::util::checkfun name ?label?</p><p>::critcl::util::def path define ?value?</p><p>::critcl::util::undef path define</p><p>::critcl::util::locate label paths ?cmd?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::util</b> package. This package provides convenience commands for advanced functionality built on top of the core. Its intended audience are mainly developers wishing to write Tcl packages with embedded C code.</p>
<p>This package resides in the Core Package Layer of CriTcl.</p>

<pre>+----------------+
|Applications    |
| critcl         |
| critcl::app    |
+----------------+
*================*
|Core Packages   |
| critcl         |
| critcl::util   |
*================*
+----------------+
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
+----------------+
</pre> <h2>API</h2>
<dl> 
<dt><b>::critcl::util::checkfun</b> <i>name</i> ?<i>label</i>?</dt> 
<dd>This command checks the build-time environment for the existence of the C function <i>name</i>. It returns <b>true</b> on success, and <b>false</b> otherwise.</dd> 
<dt><b>::critcl::util::def</b> <i>path</i> <i>define</i> ?<i>value</i>?</dt> 
<dd>This command extends the specified configuration file <i>path</i> with a <b>#define</b> directive for the named <i>define</i>. If the <i>value</i> is not specified it will default to <b>1</b>. <p>The result of the command is an empty string.</p> <p>Note that the configuration file is maintained in the <b>critcl::cache</b> directory.</p> </dd> 
<dt><b>::critcl::util::undef</b> <i>path</i> <i>define</i></dt> 
<dd>This command extends the specified configuration file <i>path</i> with an <b>#undef</b> directive for the named <i>define</i>. <p>The result of the command is an empty string.</p> <p>Note that the configuration file is maintained in the <b>critcl::cache</b> directory.</p> </dd> 
<dt><b>::critcl::util::locate</b> <i>label</i> <i>paths</i> ?<i>cmd</i>?</dt> 
<dd>This command checks the build-time environment for the existence of a file in a set of possible <i>paths</i>. <p>If the option <i>cmd</i> prefix is specified it will be called with the full path of a found file as its only argument to perform further checks. A return value of <b>false</b> will reject the path and continue the search.</p> <p>The return value of the command is the found path, as listed in <i>paths</i>. As a side effect the command will also print the found path, prefixed with the <i>label</i>, using <b>critcl::msg</b>.</p> <p>Failure to find the path is reported via <b>critcl::error</b>, and a possible empty string as the result, if <b>critcl::error</b> does not terminate execution. A relative path is resolved relative to the directory containing the <i>CriTcl script</i>.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such at <i>https://github.com/andreas-kupries/critcl</i>. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011-2024 Andreas Kupries
</pre>

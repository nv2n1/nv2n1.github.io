---
title: "scheme-ieee-1178-1990(1)"
name: "scheme-ieee-1178-1990"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scheme-ieee-1178-1990/"
description: "gsi – Gambit Scheme Interpreter and Compiler"
---

<p>gsi – Gambit Scheme Interpreter and Compiler</p> <h2>SYNOPSIS</h2>
<p>gsi [ -:arg,... ] [ -f ] [ -v ] [[-] [ -e ] [ file ]]... gsc [options] [files]</p><p>gsc-script, gsi-script, scheme-ieee-1178-1990, scheme-r4rs, scheme-srfi-0, six, and six-script: currently synonyms for gsi.</p><p>scheme-r5rs is registered in the Debian alternatives system and can be configured to point at gsi.</p><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>gsi</b> and <b>gsc</b> commands.</p>
<p>The <b>Gambit</b> programming system is a full implementation of the Scheme language which conforms to the R4RS, R5RS, and IEEE Scheme standards. It consists of two main programs: <b>gsi</b>, the Gambit Scheme interpreter, and <b>gsc</b>, the Gambit Scheme compiler. The interpreter provides an interactive environment with a debugger, while the compiler can produce stand-alone executables or modules which can be linked or loaded at run time. Interpreted code and compiled code can be freely mixed. C modules can be linked with Scheme modules.</p>
<p>The interpreter is executed in <b>interactive mode</b> when no file or `-' or `-e' option is given on the command line. When at least one file or `-' or `-e' option is present the interpreter is executed in <b>batch mode</b>.</p>
<p>Entering <b>,q</b> or (exit) at the interpreter's command prompt will exit the interpreter.</p>
<p>Entering <b>,?</b> at the interpreter's command prompt will display a list of special commands.</p>
<p>In <b>batch mode</b> the command line arguments denote files to be loaded, REPL interactions to start (`-' option), and expressions to be evaluated (`-e' option). Note that the `-' and `-e' options can be interspersed with the files on the command line and can occur multiple times. The interpreter processes the command line arguments from left to right, loading files with the `load' procedure and evaluating expressions with the `eval' procedure in the global interaction environment. After this processing the interpreter exits.</p>
<p><b>gsc-cc-o.bat</b> is a script called by <b>gsc</b> to generate object files during compilation. It takes its data from environment variables and is not intended for user interaction.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Initiate a REPL at this point. (Continue by issuing a <b>,c</b> command at the interpreter prompt)</dd> 
<dt><b>-:</b></dt> 
<dd>Comma separated list of run-time options</dd> 
<dt><b>-e</b></dt> 
<dd>Evaluate an expression.</dd> 
<dt><b>-f</b></dt> 
<dd>Skip initialization file.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for these programs is arguably too extensive to cover with man pages. Only the common command line options are given here. The programs are documented fully in <b>Gambit</b>, available on-line at the Gambit Homepage. Once package gambdoc is installed, this 200+ page document is available via the Info system (info gambit), in html via doc-base, or as files in /usr/share/doc/gambit (html, pdf, txt).</p>
<p><b>dhelp(1), <a href="/docs/linux/man/1-gcc/">gcc</a>(1), update-alternatives(8)</b></p> <h2>COPYRIGHT</h2>
<p>Gambit is Copyright (c) 1994-2015 by Marc Feeley, all rights reserved.</p>
<p>Gambit is released under a dual LGPL and Apache 2 license. <br/> For further information refer to /usr/share/doc/gambit/copyright.</p>
<p>This manual page is <br/> Copyright (c) 2006-2009 Marc Feeley and Kurt B. Kaiser &lt;kbk@shore.net&gt; <br/> Released under the same license as Gambit.</p>
 <h2>AUTHOR</h2>
<p>Gambit was written by Marc Feeley &lt;gambit@iro.umontreal.ca&gt;.</p>
<p>Homepage: http://gambitscheme.org</p>

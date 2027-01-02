---
title: "nxsh(1)"
name: "nxsh"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxsh/"
description: "nxsh – Simple shell containing NSF/NX interpreter"
---

<p>nxsh – Simple shell containing NSF/NX interpreter</p> <h2>SYNOPSIS</h2>
<p>nxsh ?-c ?arg1?? ?arg2 ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>nxsh</b> ?<b>-c</b> ?<i>arg1</i>?? ?<i>arg2</i> ...?</dt> 
<dd><b>nxsh</b> is a shell-like application that reads NX and Tcl commands from different sources and evaluates them. <p>If invoked without any arguments, <b>nxsh</b> runs in read-eval-print mode (REPL, interactive) similar to <b>tclsh</b>. In this mode, it reads commands from standard input interactively and prints command results as well as error messages to standard output. It remains active until the exit command is invoked or until it reaches end-of-file on its standard input.</p> <p>If invoked with at least one positional argument <i>arg1</i>, <b>nxsh</b> runs a NX/Tcl script sourced from a file identified by <i>arg1</i> using <b>source</b>.</p> <p>Passing the <b>-c</b> flag makes <b>nxsh</b> accept commands from the command line provided by <i>arg1</i>. If <i>arg1</i> is omitted, <b>nxsh</b> takes commands from standard input (e.g., in a pipe).</p> <p><b>nxsh</b> can be used like <b>tclsh</b> to make NX scripts directly invocable from the shell, by providing the following first line (&quot;shebang&quot;) in the respective script:</p> </dd>
</dl> <pre>	#! /usr/bin/env nxsh
</pre> <dl> 
 
<dd>A (more portable) alternative is:</dd>
</dl> <pre>	#! /bin/sh
	# the next line restarts using nxsh \
	    exec nxsh &quot;$0&quot; &quot;$@&quot;
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014-16 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>

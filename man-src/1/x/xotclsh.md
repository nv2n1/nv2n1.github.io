---
title: "xotclsh(1)"
name: "xotclsh"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xotclsh/"
description: "xotclsh – Simple shell containing NSF/XOTcl2 interpreter"
---

<p>xotclsh – Simple shell containing NSF/XOTcl2 interpreter</p> <h2>SYNOPSIS</h2>
<p>xotclsh ?fileName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>xotclsh</b> ?<i>fileName</i>?</dt> 
<dd><b>xotclsh</b> is a shell-like application that reads XOTcl2 and Tcl commands from its standard input or from <i>fileName</i> and evaluates them. If invoked without <i>fileName</i>, then it runs in REPL mode, reading commands from standard input and printing command results and error messages to standard output. It runs until the exit command is invoked or until it reaches end-of-file on its standard input. <p><b>xotclsh</b> can be used like <b>tclsh</b> to make XOTcl2 scripts directly invocable from the shell, by providing the following first line (&quot;shebang&quot;) in the respective script:</p> </dd>
</dl> <pre>	#! /usr/bin/env xotclsh
</pre> <dl> 
 
<dd>A (more portable) alternative is:</dd>
</dl> <pre>	#! /bin/sh
	# the next line restarts using xotclsh \
	    exec xotclsh &quot;$0&quot; &quot;$@&quot;
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>

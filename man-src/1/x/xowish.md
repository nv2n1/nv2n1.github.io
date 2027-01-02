---
title: "xowish(1)"
name: "xowish"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xowish/"
description: "xowish – Simple windowing shell containing NSF/XOTcl2 interpreter"
---

<p>xowish – Simple windowing shell containing NSF/XOTcl2 interpreter</p> <h2>SYNOPSIS</h2>
<p>xowish ?fileName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>xowish</b> ?<i>fileName</i>?</dt> 
<dd><b>xowish</b> is a shell-like application including Tcl and the XOTcl2 as well as the Tk toolkit. <b>xowish</b> creates a main window and, then, reads commands from its standard input or from <i>fileName</i> and evaluates them. If invoked without <i>fileName</i>, then it runs in REPL mode, reading commands from standard input. <b>xowish</b> will continue processing commands until all windows have been deleted or until end-of-file is reached on standard input. <p><b>xowish</b> can be used like <b>wish</b> to make XOTcl2 scripts directly invocable from the shell, by providing the following first line (&quot;shebang&quot;) in the respective script:</p> </dd>
</dl> <pre>	#! /usr/bin/env xowish
</pre> <dl> 
 
<dd>A (more portable) alternative is:</dd>
</dl> <pre>	#! /bin/sh
	# the next line restarts using xowish \
	    exec xowish &quot;$0&quot; &quot;$@&quot;
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright (c)  2014 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>

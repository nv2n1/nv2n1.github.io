---
title: "nxwish(1)"
name: "nxwish"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxwish/"
description: "nxwish – Simple windowing shell containing NSF/NX interpreter"
---

<p>nxwish – Simple windowing shell containing NSF/NX interpreter</p> <h2>SYNOPSIS</h2>
<p>nxwish ?fileName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>nxwish</b> ?<i>fileName</i>?</dt> 
<dd><b>nxwish</b> is a shell-like application including Tcl and the NX extension as well as the Tk toolkit. <b>nxwish</b> creates a main window and, then, reads commands from its standard input or from <i>fileName</i> and evaluates them. If invoked without <i>fileName</i>, then it runs in REPL mode, reading commands from standard input. <b>nxwish</b> will continue processing commands until all windows have been deleted or until end-of-file is reached on standard input. <p><b>nxwish</b> can be used like <b>wish</b> to make NX scripts directly invocable from the shell, by providing the following first line (&quot;shebang&quot;) in the respective script:</p> </dd>
</dl> <pre>	#! /usr/bin/env nxwish
</pre> <dl> 
 
<dd>A (more portable) alternative is:</dd>
</dl> <pre>	#! /bin/sh
	# the next line restarts using nxwish \
	    exec nxwish &quot;$0&quot; &quot;$@&quot;
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014-16 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>

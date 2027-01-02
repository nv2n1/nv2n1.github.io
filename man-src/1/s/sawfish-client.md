---
title: "sawfish-client(1)"
name: "sawfish-client"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sawfish-client/"
description: "sawfish-client – Evaluate arbitrary Lisp forms with sawfish."
---

<p>sawfish-client – Evaluate arbitrary Lisp forms with sawfish.</p> <h2>SYNOPSIS</h2>
<pre><code>sawfish-client [ --display X ] [ -q ] [ -f FUNCTION ] [ -c COMMAND ] [ -r FEATURE ] [ -e FORM ] [ - ] [ -- ]</code></pre><h2>DESCRIPTION</h2>
<p>This allows you to connect to a window manager process and evaluate arbitrary Lisp forms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display</b></dt> 
<dd>Connect to the window manager on display X</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet (perform commands asynchronously)</dd> 
<dt><b>-f</b> 	 <b>FUNCTION</b> </dt> 
<dd>Call Lisp function <i>FUNCTION</i> on the server</dd> 
<dt><b>-c</b> 	 <b>COMMAND</b> </dt> 
<dd>Call the interactive Lisp function <i>COMMAND</i></dd> 
<dt><b>-r</b> 	 <b>FEATURE</b> </dt> 
<dd>Require the module called <i>FEATURE</i></dd> 
<dt><b>-e</b> 	 <b>FORM</b> 	</dt> 
<dd>Evaluate Lisp form <i>FORM</i> on the server</dd> 
<dt><b>-</b></dt> 
<dd>Read lines of input until <i>EOF</i>, evaluating each one as it is read</dd> 
<dt><b>--</b></dt> 
<dd>Read forms from standard input until <i>EOF</i>, evaluating the whole lot in one go (inside a progn)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sawfish are documented fully by <i>John Harper</i> available via the <b>Info</b> system .</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat marillat@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others).</p>

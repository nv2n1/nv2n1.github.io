---
title: "mkdep(1)"
name: "mkdep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdep/"
description: "mkdep – construct Makefile dependency list"
---

<p><code>mkdep</code> – construct Makefile dependency list</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkdep</code></td> <td>[<code>-ap</code>] [<code>-f</code> <var>file</var>] [<var>flags</var>] <var>file</var> [<var>...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mkdep</code> takes a set of flags for the C compiler and a list of C source files as arguments and constructs a set of include file dependencies which are written into the file ``.depend''. An example of its use in a Makefile might be:</p> <pre>CFLAGS= -O -I../include
SRCS= file1.c file2.c

depend:
	mkdep ${CFLAGS} ${SRCS}</pre> <p>where the macro SRCS is the list of C source files and the macro CFLAGS is the list of flags for the C compiler.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Append to the output file, so that multiple <code>mkdep</code>'s may be run from a single Makefile.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Write the include file dependencies to <var>file</var>, instead of the default ``.depend''.</dd> 
<dt><code>-p</code></dt> 
<dd>Cause <code>mkdep</code> to produce dependencies of the form: <pre>program: program.c</pre> <p>so that subsequent makes will produce <var>program</var> directly from its C module rather than using an intermediate .o module. This is useful for programs whose source is contained in a single module.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cc/">cc</a>(1), <a href="/docs/linux/man/1-cpp/">cpp</a>(1), <a href="/docs/linux/man/1-make/">make</a>(1)</p> <h2>FILES</h2>
<dl> 
<dt>.depend</dt> 
<dd>file containing list of dependencies</dd>
</dl> <h2>HISTORY</h2>
<p>The <code>mkdep</code> command appeared in 4.3BSD-Tahoe.</p>

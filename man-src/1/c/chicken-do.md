---
title: "chicken-do(1)"
name: "chicken-do"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chicken-do/"
description: "chicken-do – run a shell command unless the target exists and any dependency is not newer than the target"
---

<p><code>chicken-do</code> – run a shell command unless the target exists and any dependency is not newer than the target</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chicken-do</code></td> <td>[<code>-q</code>] [<code>-h</code>] [<code>--</code>] <var>TARGET ...</var> : <var>DEPENDENCY ...</var> : <var>COMMAND ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>If the files <i>TARGET ...</i> do not exist, or if any of the files in <i>DEPENDENCY ...</i> are newer than one of the target files, then execute the shell commands in <i>COMMAND ...</i>.</p>
<p>The program accepts the following options:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Show usage and exit.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet operation - do not print shell commands when they are executed.</dd> 
<dt><code>--</code></dt> 
<dd>Treat all following tokens as target filenames, even if they begin with a <code>-</code> character.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>chicken-do</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Build a C program from sources:</p>

<p><code>$ chicken-do prg: prg.c inc.h: gcc prg.c -o prg</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-chicken-status/">chicken-status</a>(1), <a href="/docs/linux/man/1-chicken-install/">chicken-install</a>(1), <a href="/docs/linux/man/1-chicken-uninstall/">chicken-uninstall</a>(1), <a href="/docs/linux/man/1-csc/">csc</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>

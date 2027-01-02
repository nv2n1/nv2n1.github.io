---
title: "cunloop(1)"
name: "cunloop"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cunloop/"
description: "cunloop – unloop C loops"
---

<p><code>cunloop</code> – unloop C loops</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cunloop</code></td> <td>[<code>-V</code>] [<code>-o</code> <var>file</var>] [<code>-p</code> <var>prefix</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cunloop</code> utility unloops the C language loop and branch instructions <code>while</code>, <code>do</code>, <code>for, if</code> into a sequence of <code>goto</code> instuctions to render the source file unreadable.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-p</code> <var>prefix</var></dt> 
<dd>Set the identifier prefix for generating the labels.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cobfusc(1), <a href="/docs/linux/man/1-indent/">indent</a>(1)</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;</p>

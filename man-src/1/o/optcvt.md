---
title: "optcvt(1)"
name: "optcvt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-optcvt/"
description: "tcvt – two column virtual terminal"
---

<p>tcvt – two column virtual terminal</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcvt</code></td> <td>[<code>-c</code> <var>columns</var>] [<code>-h</code>] [<code>-r</code>] [<code>-</code><code>-</code>] <var>program options</var></td> </tr>
</table><table> <tr> <td><code>optcvt</code></td> <td><var>program options</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The two column virtual terminal emulates a virtual terminal inside another virtual terminal. The emulated virtual terminal is twice as tall and half as wide as the original terminal. The upper half of the virtual terminal goes to the left and the lower half goes to the right of the original terminal. An <b>ANSI</b> terminal is emulated.</p>
<p>While <b>tcvt</b> does this conversion unconditionally, the <b>optcvt</b> can be used with smaller terminals. It will only invoke <b>tcvt</b>, if the terminal is wide enough and otherwise simply exec the passed program.</p> <h2>OPTIONS</h2>
<p>Both programs take a program and options to that program. They execute the given program. If no program is given a shell is executed.</p>
<p>In addition the <b>tcvt</b> tool accepts a few switches.</p>
<dl> 
<dt><code>-c</code>, <code>--columns</code></dt> 
<dd>Specify the number of columns. This defaults to two.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print a quick option overview and exit.</dd> 
<dt><code>-r</code>, <code>--reverse</code></dt> 
<dd>Order columns so that the last one is the left most.</dd> 
<dt><code>-</code><code>-</code></dt> 
<dd>Signal end of options.</dd>
</dl>
<p>Any non-option argument signals the end of options for <b>tcvt</b>.</p> <h2>EXIT STATUS</h2>
<p>The exit status of the wrapped program is propagated. When <b>tcvt</b> produces an error of its own, 255 is returned.</p> <h2>BUGS</h2>
<p>Not all <b>ANSI</b> terminal features are emulated. If you experience rendering issues, you can export the environment variable <b>TCVT_DEVEL</b>. It causes <b>tcvt</b> to crash upon seeing an unimplemented character sequence. The error message includes the unrecognized sequence.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-screen/">screen</a>(1) splitvt(1)</p> <h2>AUTHOR</h2>
<p>Helmut Grohne &lt;helmut@subdivi.de&gt;</p> <h2>AVAILABILITY</h2>
<p><b>tcvt</b> is available at http://subdivi.de/~helmut/tcvt/.</p>

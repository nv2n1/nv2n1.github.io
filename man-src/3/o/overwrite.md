---
title: "overwrite(3)"
name: "overwrite"
section: "3"
letter: "o"
url: "/docs/linux/man/3-overwrite/"
description: "overlay, overwrite, copywin – overlay curses windows and manipulate them"
---

<p><b>overlay</b>, <b>overwrite</b>, <b>copywin</b> - overlay <i>curses</i> windows and manipulate them</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int overlay(const WINDOW *srcwin, WINDOW *dstwin);
int overwrite(const WINDOW *srcwin, WINDOW *dstwin);
int copywin(const WINDOW *srcwin, WINDOW *dstwin, int sminrow,
      int smincol, int dminrow, int dmincol, int dmaxrow,
      int dmaxcol, int overlay);</code></pre><h2>DESCRIPTION</h2> <h3>overlay, overwrite</h3>
<p>The <b>overlay</b> and <b>overwrite</b> routines overlay <i>srcwin</i> on top of <i>dstwin</i>. <i>scrwin</i> and <i>dstwin</i> are not required to be the same size; only text where the two windows overlap is copied. The difference is that <b>overlay</b> is non-destructive (blanks are not copied) whereas <b>overwrite</b> is destructive.</p> <h3>copywin</h3>
<p>The <b>copywin</b> routine provides a finer granularity of control over the <b>overlay</b> and <b>overwrite</b> routines. As in the <b>prefresh</b> routine, a rectangle is specified in the destination window, (<i>dminrow</i>, <i>dmincol</i>) and (<i>dmaxrow</i>, <i>dmaxcol</i>), and the upper-left-corner coordinates of the source window, (<i>sminrow</i>, <i>smincol</i>). If the argument <i>overlay</i> is <b>true</b>, then copying is non-destructive, as in <b>overlay</b>.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li>either of the window pointers are null, or</li> <li>any part of the window would be placed off-screen.</li>
</ul> <h2>NOTES</h2>
<p><b>overlay</b> and <b>overwrite</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them. It adds <i>const</i> qualifiers to the arguments. It further specifies their behavior in the presence of characters with multibyte renditions (not yet supported in this implementation).</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>pad</b>(3NCURSES), <b>refresh</b>(3NCURSES)</p>

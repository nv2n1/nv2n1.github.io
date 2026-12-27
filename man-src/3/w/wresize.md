---
title: "wresize(3)"
name: "wresize"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wresize/"
description: "wresize – resize a curses window"
---

<p><b>wresize</b> - resize a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int wresize(WINDOW * win, int lines, int columns);</code></pre><h2>DESCRIPTION</h2>
<p><b>wresize</b>, an <i>ncurses</i> extension to the <i>curses</i> library, reallocates storage for <i>win</i>, adjusting its dimensions to <i>lines</i> and <i>columns</i>. If either dimension is larger than its current value, <i>ncurses</i> fills the expanded part of the window with the window's background character as configured by <b>wbkgdset</b>(3NCURSES) (wide-character API: <b>wbkgrndset</b>(3NCURSES)).</p> <h2>RETURN VALUE</h2>
<p><b>wresize</b> returns <b>OK</b> on success and <b>ERR</b> on failure. It fails if either <i>lines</i> or <i>columns</i> is less than or equal to zero, or if an error occurs while (re)allocating memory for <i>win</i>.</p> <h2>NOTES</h2>
<p>The only restriction placed on the values of <i>lines</i> and <i>columns</i> is that they be greater than zero. They are <i>not</i> compared to the dimensions of the <i>curses</i> screen; this keeps the logic of <b>resizeterm</b>(3NCURSES) simple. The caller must ensure that <i>win</i>'s dimensions fit within those of the screen.</p> <h2>EXTENSIONS</h2>
<p><b>wresize</b> is an <b>ncurses</b>(3NCURSES) extension, and is not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>NetBSD <i>curses</i> adopted <i>wresize</i> in 2001 (release 1.5.3), and <i>PDCurses</i> in 2004 (version 2.7).</p>
<p>It is not possible to resize windows with SVr4 <i>curses</i>.</p> <h2>HISTORY</h2>
<p>Thomas Dickey developed <i>wresize</i> as an extension to BSD <i>curses</i> in 1988, and brought it to <i>ncurses</i> in mid-1995.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>resizeterm</b>(3NCURSES)</p>

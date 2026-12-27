---
title: "getbegyx(3)"
name: "getbegyx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getbegyx/"
description: "getyx, getparyx, getbegyx, getmaxyx – get curses cursor and window coordinates"
---

<p><b>getyx</b>, <b>getparyx</b>, <b>getbegyx</b>, <b>getmaxyx</b> - get <i>curses</i> cursor and window coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
void getyx(WINDOW *win, int y, int x);
void getbegyx(WINDOW *win, int y, int x);
void getmaxyx(WINDOW *win, int y, int x);
void getparyx(WINDOW *win, int y, int x);</code></pre><h2>DESCRIPTION</h2>
<p>These macros obtain the cursor position and bounds information of a <i>curses</i> window <i>win</i>. <b>getyx</b> stores <i>win</i>'s cursor position in the variables <i>y</i> and <i>x</i>. <b>getmaxyx</b> stores <i>win</i>'s maximum valid line and column dimensions in <i>y</i> and <i>x</i>, respectively. Those are one more than the corresponding maximum positions. <b>getbegyx</b> similarly stores the position of <i>win</i>'s origin relative to that of the screen (for <b>stdscr</b>, these coordinates are always <b>0</b>).</p>
<p>If <i>win</i> is a subwindow (see <b>subwin</b>(3NCURSES)), the <b>getparyx</b> macro places the coordinates of its origin relative to its parent window into <i>y</i> and <i>x</i>, and <b>-1</b> into both if it is not.</p> <h2>RETURN VALUE</h2>
<p>No return values are defined for macros. Do not use them as the right-hand side of assignment statements.</p> <h2>NOTES</h2>
<p>All of these interfaces are implemented as macros. An “&amp;” operator is not necessary before the variables <i>y</i> and <i>x</i>.</p> <h2>PORTABILITY</h2>
<p>These macros are described in X/Open Curses Issue 4.</p>
<p><i>ncurses</i> also provides functions <i>getbegy</i>, <i>getbegx</i>, <i>getcury</i>, <i>getcurx</i>, <i>getmaxy</i>, <i>getmaxx</i>, <i>getpary</i>, and <i>getparx</i> for compatibility with System V <i>curses</i> that were not standardized; see <b>legacy</b>(3NCURSES).</p>
<p>Although X/Open Curses does not address the issue, many implementations expose members of the <i>WINDOW</i> structure containing values corresponding to these macros. Do not rely on their availability; some implementations make <i>WINDOW</i> opaque (that is, they do not allow direct access to its members).</p>
<p>Besides the problem of opaque structures, the data stored in like-named members may not have values of the same meaning across different implementations. For example, the values of <i>WINDOW._maxx</i> and <i>WINDOW._maxy</i> in <i>ncurses</i> have long differed by one from some other implementations. The <i>getmaxyx</i> macro hides this difference.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>getyx</i>.</p>
<p>SVr3 (1987) added <i>getbegyx</i> and <i>getmaxyx</i>. SVr3.1 later that year supplied <i>getparyx</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>legacy</b>(3NCURSES), <b>opaque</b>(3NCURSES)</p>

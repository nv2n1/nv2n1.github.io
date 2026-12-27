---
title: "wmove(3)"
name: "wmove"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmove/"
description: "move, wmove – move cursor in a curses window"
---

<p><b>move</b>, <b>wmove</b> - move cursor in a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int move(int y, int x);
int wmove(WINDOW * win, int y, int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>wmove</b> relocates the cursor associated with the <i>curses</i> window <i>win</i> to line <i>y</i> and column <i>x</i>. The terminal's cursor does not move until <b>refresh</b>(3NCURSES) is called. The position (<i>y</i>, <i>x</i>) is relative to the upper left-hand corner of the window, which has coordinates (0, 0). <b>move</b> similarly moves the cursor in the <b>stdscr</b> window.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure. In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for <b>wmove</b>) <i>win</i> is a null pointer, or</li> <li>the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</li>
</ul> <h2>NOTES</h2>
<p><b>move</b> may be implemented as a macro.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>refresh</b>(3NCURSES)</p>

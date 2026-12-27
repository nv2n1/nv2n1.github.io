---
title: "mvwaddnstr(3)"
name: "mvwaddnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwaddnstr/"
description: "addstr, waddstr, mvaddstr, mvwaddstr, addnstr, waddnstr, mvaddnstr, mvwaddnstr – add a string to a curses window and advance the cursor"
---

<p><b>addstr</b>, <b>waddstr</b>, <b>mvaddstr</b>, <b>mvwaddstr</b>, <b>addnstr</b>, <b>waddnstr</b>, <b>mvaddnstr</b>, <b>mvwaddnstr</b> - add a string to a <i>curses</i> window and advance the cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int addstr(const char * str);
int waddstr(WINDOW * win, const char * str);
int mvaddstr(int y, int x, const char * str);
int mvwaddstr(WINDOW * win, int y, int x, const char * str);
int addnstr(const char * str, int n);
int waddnstr(WINDOW * win, const char * str, int n);
int mvaddnstr(int y, int x, const char * str, int n);
int mvwaddnstr(WINDOW * win, int y, int x, const char * str, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>waddstr</b> writes the characters of the (null-terminated) string <i>str</i> to the window <i>win</i>, as if by calling <b>waddch</b>(3NCURSES) for each <i>char</i> in <i>str</i>. <b>waddnstr</b> is similar, but writes at most <i>n</i> characters. If <i>n</i> is -1, <b>waddnstr</b> writes the entire string. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li><i>str</i> is a null pointer,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li>an internal <b>waddch</b>(3NCURSES) call returns <b>ERR</b>.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>waddnstr</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>waddstr</i> along with its variants, the latter defined as macros.</p>
<p>SVr3.1 (1987) added <i>waddnstr</i> (and its variants) redefining <i>waddstr</i> as a macro wrapping it.</p> <h2>SEE ALSO</h2>
<p><b>addwstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>addchstr</b>(3NCURSES)</p>

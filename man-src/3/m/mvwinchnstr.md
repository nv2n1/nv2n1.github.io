---
title: "mvwinchnstr(3)"
name: "mvwinchnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinchnstr/"
description: "inchstr, inchnstr, winchstr, winchnstr, mvinchstr, mvinchnstr, mvwinchstr, mvwinchnstr – get a curses character string from a window"
---

<p><b>inchstr</b>, <b>inchnstr</b>, <b>winchstr</b>, <b>winchnstr</b>, <b>mvinchstr</b>, <b>mvinchnstr</b>, <b>mvwinchstr</b>, <b>mvwinchnstr</b> - get a <i>curses</i> character string from a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int inchstr(chtype * chstr);
int inchnstr(chtype * chstr, int n);
int winchstr(WINDOW * win, chtype * chstr);
int winchnstr(WINDOW * win, chtype * chstr, int n);
int mvinchstr(int y, int x, chtype * chstr);
int mvinchnstr(int y, int x, chtype * chstr, int n);
int mvwinchstr(WINDOW * win, int y, int x, chtype * chstr);
int mvwinchnstr(WINDOW * win, int y, int x, chtype * chstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>winchstr</b> extracts a <i>curses</i> character string from a <i>curses</i> window <i>win</i>, starting at the cursor and stopping at the end of the line, and stores it in <i>chstr</i>, terminating it with a null <i>curses</i> character. <b>winchnstr</b> does the same, but copies at most <i>n</i> <i>curses</i> characters from <i>win</i>. A negative <i>n</i> implies no limit; <b>winchnstr</b> then works like <b>winchstr</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li><i>chstr</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>winchnstr</b> may be implemented as macros.</p>
<p>Reading a line that overflows the array pointed to by <i>chstr</i> and its variants causes undefined results. Instead, use the <i>n</i>-infixed functions with a positive <i>n</i> argument no larger than the size of the buffer backing <i>chstr</i>.</p> <h2>EXTENSIONS</h2>
<p><b>inchnstr</b>, <b>winchnstr</b>, <b>mvinchnstr</b>, and <b>mvwinchnstr</b>'s acceptance of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them. It characterizes the strings stored by these functions as containing “at most <i>n</i> elements” from a window, but does not specify whether the string stored by these functions is null-terminated.</p>
<p>SVr4 does not document whether it null-terminates the <i>curses</i> character string it stores in <i>chstr</i>, and does not document whether a trailing null <i>curses</i> character counts toward the length limit <i>n</i>.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>SVr3.1 (1987) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>in_wchstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>inch</b>(3NCURSES), <b>inwstr</b>(3NCURSES)</p>

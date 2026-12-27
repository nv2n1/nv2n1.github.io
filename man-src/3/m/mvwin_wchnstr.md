---
title: "mvwin_wchnstr(3)"
name: "mvwin_wchnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwin_wchnstr/"
description: "in_wchstr, in_wchnstr, win_wchstr, win_wchnstr, mvin_wchstr, mvin_wchnstr, mvwin_wchstr, mvwin_wchnstr – get a curses complex character string from a window"
---

<p><b>in_wchstr</b>, <b>in_wchnstr</b>, <b>win_wchstr</b>, <b>win_wchnstr</b>, <b>mvin_wchstr</b>, <b>mvin_wchnstr</b>, <b>mvwin_wchstr</b>, <b>mvwin_wchnstr</b> - get a <i>curses</i> complex character string from a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int in_wchstr(cchar_t * wchstr);
int win_wchstr(WINDOW * win, cchar_t * wchstr);
int mvin_wchstr(int y, int x, cchar_t * wchstr);
int mvwin_wchstr(WINDOW * win, int y, int x, cchar_t * wchstr);
int in_wchnstr(cchar_t * wchstr, int n);
int win_wchnstr(WINDOW * win, cchar_t * wchstr, int n);
int mvin_wchnstr(int y, int x, cchar_t * wchstr, int n);
int mvwin_wchnstr(WINDOW * win, int y, int x, cchar_t * wchstr, int n)</code></pre><h2>DESCRIPTION</h2>
<p><b>win_wchstr</b> extracts a <i>curses</i> complex character string from a <i>curses</i> window <i>win</i>, starting at the cursor and stopping at the end of the line, and stores it in <i>wchstr</i>, terminating it with a wide null <i>curses</i> character. <b>win_wchnstr</b> does the same, but copies at most <i>n</i> <i>curses</i> complex characters from <i>win</i>. A negative <i>n</i> implies no limit; <b>win_wchnstr</b> then works like <b>win_wchstr</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li><i>wchstr</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>win_wchnstr</b> may be implemented as macros.</p>
<p>Reading a line that overflows the array pointed to by <i>wchstr</i> and its variants causes undefined results. Instead, use the <i>n</i>-infixed functions with a positive <i>n</i> argument no larger than the size of the buffer backing <i>wchstr</i>.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified a function named <i>winwchstr</i> (and the usual variants). This was a later addition to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). It differed from X/Open's later <i>win_wchstr</i> in that it took an argument of type pointer-to-<i>chtype</i> instead of pointer-to-<i>cchar_t</i>.</p> <h2>SEE ALSO</h2>
<p><b>inchstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>inwstr</b>(3NCURSES), <b>in_wch</b>(3NCURSES)</p>

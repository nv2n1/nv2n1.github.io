---
title: "mvwinnstr(3)"
name: "mvwinnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinnstr/"
description: "instr, winstr, mvinstr, mvwinstr, innstr, winnstr, mvinnstr, mvwinnstr – get a string from a curses window"
---

<p><b>instr</b>, <b>winstr</b>, <b>mvinstr</b>, <b>mvwinstr</b>, <b>innstr</b>, <b>winnstr</b>, <b>mvinnstr</b>, <b>mvwinnstr</b> - get a string from a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int instr(char * str);
int winstr(WINDOW * win, char * str);
int mvinstr(int y, int x, char * str);
int mvwinstr(WINDOW * win, int y, int x, char * str);
int innstr(char * str, int n);
int winnstr(WINDOW * win, char * str, int n);
int mvinnstr(int y, int x, char * str, int n);
int mvwinnstr(WINDOW * win, int y, int x, char * str, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>winstr</b> extracts a string from a <i>curses</i> window <i>win</i>, starting at the cursor and stopping at the end of the line, and stores it in <i>str</i>, terminating it with a null character and omitting any attributes and color pair identifier that <i>curses</i> associates with each character. <b>winnstr</b> does the same, but copies at most <i>n</i> characters from <i>win</i>. A negative <i>n</i> implies no limit; <b>winnstr</b> then works like <b>winstr</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return the count of characters copied from <i>win</i> to <i>str</i> (not including the null terminator), or <b>ERR</b> upon failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li><i>str</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>winnstr</b> may be implemented as macros.</p>
<p>Reading a line that overflows the array pointed to by <i>str</i> with and its variants causes undefined results. Instead, use the <i>n</i>-infixed functions with a positive <i>n</i> argument no larger than the size of the buffer backing <i>str</i>.</p> <h2>EXTENSIONS</h2>
<p><b>innstr</b>, <b>winnstr</b>, <b>mvinnstr</b>, and <b>mvwinnstr</b>'s acceptance of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>X/Open Curses Issues 4 and 7 both state that <i>instr</i>, <i>winstr</i>, <i>mvinstr</i>, and <i>mvwinstr</i> return <i>OK</i> rather than a character count. This is likely an erratum.</p>
<ul> <li>SVr3.1 and SVr4 implemented <i>winstr</i> as a wrapper around <i>winnstr</i>, returning the latter's return value. X/Open Curses's specification thus may have been an editorial solecism copied from System V's documentation (see below) by X/Open, rather than an intentional change.</li> <li><i>ncurses</i> retains compatibility with System V <i>curses</i> behavior.</li>
</ul>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>SVr4 does not document whether <i>n</i> counts the null terminator that these functions write to <i>str</i>.</p> <h2>HISTORY</h2>
<p>SVr3.1 (1987) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>inwstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>inch</b>(3NCURSES), <b>inchstr</b>(3NCURSES)</p>

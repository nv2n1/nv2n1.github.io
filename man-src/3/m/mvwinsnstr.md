---
title: "mvwinsnstr(3)"
name: "mvwinsnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinsnstr/"
description: "insstr, winsstr, mvinsstr, mvinsnstr, insnstr, winsnstr, mvwinsstr, mvwinsnstr – insert a string in a curses window"
---

<p><b>insstr</b>, <b>winsstr</b>, <b>mvinsstr</b>, <b>mvinsnstr</b>, <b>insnstr</b>, <b>winsnstr</b>, <b>mvwinsstr</b>, <b>mvwinsnstr</b> - insert a string in a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int insstr(const char * str);
int winsstr(WINDOW * win, const char * str);
int mvinsstr(int y, int x, const char * str);
int mvwinsstr(WINDOW * win, int y, int x, const char * str);
int insnstr(const char * str, int n);
int winsnstr(WINDOW * win, const char * str, int n);
int mvinsnstr(int y, int x, const char * str, int n);
int mvwinsnstr(WINDOW * win, int y, int x, const char * str, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>winsstr</b> inserts a string <i>str</i> before the character at the cursor in window <i>win</i> as if by calling <b>winsch</b>(3NCURSES) for each <i>char</i> in <i>str</i>. No line wrapping is performed. Characters to the right of the cursor are shifted right; those at the right edge of the window may be lost. <b>winsstr</b> stops inserting if it would have to wrap to the next line to write the next <i>char</i> in <i>str</i>. The cursor position does not change (after moving to (<i>y</i>, <i>x</i>), if specified). <b>insnstr</b> does the same, but inserts at most <i>n</i> characters, or as many as possible (up to the end of the line) if <i>n</i> is negative. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li><i>win</i> is <i>NULL</i>,</li> <li><i>str</i> is <i>NULL</i>, or</li> <li>an internal <b>winsch</b>(3NCURSES) call returns <b>ERR</b>.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>winsnstr</b> may be implemented as macros.</p> <h2>EXTENSIONS</h2>
<p><b>insnstr</b>, <b>winsnstr</b>, <b>mvinsnstr</b>, and <b>mvwinsnstr</b>'s acceptance of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>Issue 4 distinguished <i>insnstr</i> and <i>winsnstr</i> from the other functions documented above by stating they “do not perform wrapping”. This was probably an error, since it makes this group of functions inconsistent. No implementation of <i>curses</i> manifests this inconsistency, and Issue 7 removed the claim.</p>
<p>Issue 4 states that the entire string is inserted if <i>n</i> is less than 1. This is probably an error, because it is inconsistent with other functions such as <i>waddstr</i>, and differs from the SVr4 <i>curses</i> and Solaris <i>xcurses</i> implementations. Nevertheless, Issue 7 retains the language.</p> <h2>HISTORY</h2>
<p>SVr3.1 (1987) introduced <i>winsstr</i> and <i>winsnstr</i> and their variants.</p> <h2>SEE ALSO</h2>
<p><b>ins_wstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>inch</b>(3NCURSES), <b>ins_wstr</b>(3NCURSES), <b>util</b>(3NCURSES)</p>

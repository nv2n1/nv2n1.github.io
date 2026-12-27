---
title: "mvwin_wch(3)"
name: "mvwin_wch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwin_wch/"
description: "in_wch, win_wch, mvin_wch, mvwin_wch – get a curses complex character from a window"
---

<p><b>in_wch</b>, <b>win_wch</b>, <b>mvin_wch</b>, <b>mvwin_wch</b> - get a <i>curses</i> complex character from a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int in_wch(cchar_t * wch);
int win_wch(WINDOW * win, cchar_t * wch);
int mvin_wch(int y, int x, cchar_t * wch);
int mvwin_wch(WINDOW * win, int y, int x, cchar_t * wch);</code></pre><h2>DESCRIPTION</h2>
<p><b>win_wch</b> copies the <i>curses</i> complex character at the cursor position in <i>win</i> into <i>wch</i>. Use <b>getcchar</b>(3NCURSES) to extract its character code, attributes, and color pair identifier. <b>ncurses</b>(3NCURSES) describes the variants of this function.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if <i>win</i> is <i>NULL</i>.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>in_wch</b>, <b>mvin_wch</b>, and <b>mvwin_wch</b> may be implemented as macros.</p>
<p>Unlike <b>winch</b>(3NCURSES), <b>win_wch</b> and its variants store the value of the retrieved character in an additional <i>wch</i> parameter instead of the return value.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified a function named <i>winwch</i> (and the usual variants). This was a later addition to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). It differed from X/Open's later <i>win_wch</i> in that it returned a value of type <i>chtype</i> instead of <i>cchar_t</i>.</p> <h2>SEE ALSO</h2>
<p><b>inch</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>inwstr</b>(3NCURSES)</p>

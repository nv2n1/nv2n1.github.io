---
title: "mvwins_wch(3)"
name: "mvwins_wch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwins_wch/"
description: "ins_wch, wins_wch, mvins_wch, mvwins_wch – insert a curses complex character in a window"
---

<p><b>ins_wch</b>, <b>wins_wch</b>, <b>mvins_wch</b>, <b>mvwins_wch</b> - insert a <i>curses</i> complex character in a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int ins_wch(const cchar_t * wch);
int wins_wch(WINDOW * win, const cchar_t * wch);
int mvins_wch(int y, int x, const cchar_t * wch);
int mvwins_wch(WINDOW * win, int y, int x, const cchar_t * wch);</code></pre><h2>DESCRIPTION</h2>
<p><b>wins_wch</b> inserts the <i>curses</i> complex character <i>wch</i> at the cursor position in the window <i>win</i>. The character previously at the cursor and any to its right move one cell to the right; the formerly rightmost character on the line is discarded. Unlike <b>add_wch</b>(3NCURSES), <b>wins_wch</b> does not advance the cursor. <b>ncurses</b>(3NCURSES) describes the variants of this function.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li>the <i>curses</i> screen has not been initialized, or</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>ins_wch</b>, <b>mvins_wch</b>, and <b>mvwins_wch</b> may be implemented as macros.</p>
<p><i>curses</i> does not necessarily employ the terminal's <b>insert_character</b> (<b>ich1</b>) capability to achieve insertion.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified a function named <i>winswch</i> (and the usual variants). This was a later addition to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). It differed from X/Open's later <i>wins_wch</i> in that it took an argument of type <i>chtype</i> instead of <i>cchar_t</i>.</p> <h2>SEE ALSO</h2>
<p><b>insch</b>(3NCURSES) describes comparable functions in the non-wide-character <i>curses</i> configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

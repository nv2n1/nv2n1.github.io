---
title: "mvwinsch(3)"
name: "mvwinsch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinsch/"
description: "insch, winsch, mvinsch, mvwinsch – insert a curses character in a window"
---

<p><b>insch</b>, <b>winsch</b>, <b>mvinsch</b>, <b>mvwinsch</b> - insert a <i>curses</i> character in a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int insch(chtype ch);
int winsch(WINDOW * win, chtype ch);
int mvinsch(int y, int x, chtype ch);
int mvwinsch(WINDOW * win, int y, int x, chtype ch);</code></pre><h2>DESCRIPTION</h2>
<p><b>winsch</b> inserts the <i>curses</i> character <i>ch</i> at the cursor position in the window <i>win</i>. The character previously at the cursor and any to its right move one cell to the right; the formerly rightmost character on the line is discarded. Unlike <b>addch</b>(3NCURSES), <b>winsch</b> does not advance the cursor. <b>ncurses</b>(3NCURSES) describes the variants of this function.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li>the <i>curses</i> screen has not been initialized, or</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>insch</b>, <b>mvinsch</b>, and <b>mvwinsch</b> may be implemented as macros.</p>
<p><i>curses</i> does not necessarily employ the terminal's <b>insert_character</b> (<b>ich1</b>) capability to achieve insertion.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>ins_wch</b>(3NCURSES) describes comparable functions in the wide-character <i>curses</i> configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

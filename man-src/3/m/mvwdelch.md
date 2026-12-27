---
title: "mvwdelch(3)"
name: "mvwdelch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwdelch/"
description: "delch, wdelch, mvdelch, mvwdelch – delete a character from a curses window"
---

<p><b>delch</b>, <b>wdelch</b>, <b>mvdelch</b>, <b>mvwdelch</b> - delete a character from a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int delch(void);
int wdelch(WINDOW * win);
int mvdelch(int y, int x);
int mvwdelch(WINDOW * win, int y, int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>wdelch</b> deletes the character at the cursor position in <i>win</i>. It moves all characters to the right of the cursor on the same line to the left one position and replaces the contents of the rightmost position on the line with the window's background character; see <b>bkgd</b>(3NCURSES) (wide-character API users: <b>bkgrnd</b>(3NCURSES)). The cursor position does not change (after moving to (<i>y</i>, <i>x</i>), if specified). <b>ncurses</b>(3NCURSES) describes the variants of this function.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized, or</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>delch</b>, <b>mvdelch</b>, and <b>mvwdelch</b> may be implemented as macros.</p>
<p>A terminal's <b>delete_character</b> (<b>dch1</b>) capability is not necessarily employed.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced <i>wdelch</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES)</p>

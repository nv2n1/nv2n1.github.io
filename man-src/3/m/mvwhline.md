---
title: "mvwhline(3)"
name: "mvwhline"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwhline/"
description: "border, wborder, box, hline, whline, vline, wvline, mvhline, mvwhline, mvvline, mvwvline – draw borders and lines in a curses window of characters"
---

<p><b>border</b>, <b>wborder</b>, <b>box</b>, <b>hline</b>, <b>whline</b>, <b>vline</b>, <b>wvline</b>, <b>mvhline</b>, <b>mvwhline</b>, <b>mvvline</b>, <b>mvwvline</b> - draw borders and lines in a <i>curses</i> window of characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int border(chtype ls, chtype rs, chtype ts, chtype bs,
      chtype tl, chtype tr, chtype bl, chtype br);
int wborder(WINDOW *win, chtype ls, chtype rs,
      chtype ts, chtype bs, chtype tl, chtype tr,
      chtype bl, chtype br);
int box(WINDOW *win, chtype verch, chtype horch);
int hline(chtype ch, int n);
int whline(WINDOW *win, chtype ch, int n);
int mvhline(int y, int x, chtype ch, int n);
int mvwhline(WINDOW *win, int y, int x, chtype ch, int n);
int vline(chtype ch, int n);
int wvline(WINDOW *win, chtype ch, int n);
int mvvline(int y, int x, chtype ch, int n);
int mvwvline(WINDOW *win, int y, int x, chtype ch, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wborder</b> and <b>border</b> draw a box at the edges of the specified window or <b>stdscr</b>, respectively. Each <i>chtype</i> argument corresponds to a geometric component of the border as follows:</p>
<p><i>ls</i> - left side,
<br/>
<i>rs</i> - right side,
<br/>
<i>ts</i> - top side,
<br/>
<i>bs</i> - bottom side,
<br/>
<i>tl</i> - top left-hand corner,
<br/>
<i>tr</i> - top right-hand corner,
<br/>
<i>bl</i> - bottom left-hand corner, and
<br/>
<i>br</i> - bottom right-hand corner.</p>
<p>If any <i>chtype</i> argument is <b>0</b>, then <i>curses</i> uses forms-drawing characters (see <b>addch</b>(3NCURSES)) in the following correspondence:</p>
<p><b>ACS_VLINE</b>,
<br/>
<b>ACS_VLINE</b>,
<br/>
<b>ACS_HLINE</b>,
<br/>
<b>ACS_HLINE</b>,
<br/>
<b>ACS_ULCORNER</b>,
<br/>
<b>ACS_URCORNER</b>,
<br/>
<b>ACS_LLCORNER</b>, and
<br/>
<b>ACS_LRCORNER</b>.</p>
<p><b>box(</b><i>win</i><b>,</b> <i>verch</i><b>,</b> <i>horch</i><b>)</b> is shorthand for “<b>wborder(</b><i>win</i><b>,</b> <i>verch</i><b>,</b> <i>verch</i><b>,</b> <i>horch</i><b>,</b> <i>horch</i><b>,</b> <b>0, 0, 0, 0)</b>”.</p>
<p><b>whline</b> draws a horizontal line of <i>ch</i> from left to right, and <b>wvline</b> a vertical one from top to bottom, stopping once <i>n</i> characters have been drawn or upon reaching the boundary of <i>win</i>. These functions do not update the cursor position (beyond any motion directed by their “mv” variants). <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>,</p>
<ul> <li>these functions fail if the screen is not initialized; and</li> <li>functions taking a <i>WINDOW</i> pointer argument fail if <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>Unusually, there is no <b>wbox</b> function; <b>box</b> behaves as one would expect <b>wbox</b> to, accepting a <i>WINDOW</i> pointer argument.</p>
<p><b>border</b>, <b>box</b>, <b>hline</b>, <b>mvhline</b>, <b>mvwhline</b>, <b>vline</b>, <b>mvvline</b>, and <b>mvwvline</b> may be implemented as macros.</p>
<p>Borders drawn by these functions are <i>interior</i> borders.</p> <h2>PORTABILITY</h2>
<p>These functions are described in X/Open Curses Issue 4. It specifies no error conditions for them.</p>
<p>SVr4 documentation says that these functions return <i>OK</i> “or a non-negative integer if <i>immedok()</i> is set”, referring to the return value from <i>wrefresh</i>, which in SVr4 returns a count of characters written to the window if its <i>immedok</i> property is set; in <i>ncurses</i>, it does not.</p>
<p>BSD <i>curses</i> drew boxes with <i>horch</i> in <i>every</i> character cell of the top and bottom lines of the window, whereas SVr3.1 and later <i>curses</i>, because its <i>box</i> wrapped <i>wborder</i>, used the default corner characters.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>box</i>, defining it as a function.</p>
<p>SVr3.1 (1987) added <i>whline</i> and <i>wvline</i> and their variants, as well as <i>border</i> and <i>wborder</i>, redefining <i>box</i> as a macro wrapping the latter.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>outopts</b>(3NCURSES)</p>

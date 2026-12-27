---
title: "mvwaddchnstr(3)"
name: "mvwaddchnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwaddchnstr/"
description: "addchstr, waddchstr, mvaddchstr, mvwaddchstr, addchnstr, waddchnstr, mvaddchnstr, mvwaddchnstr – add a curses character string to a window"
---

<p><b>addchstr</b>, <b>waddchstr</b>, <b>mvaddchstr</b>, <b>mvwaddchstr</b>, <b>addchnstr</b>, <b>waddchnstr</b>, <b>mvaddchnstr</b>, <b>mvwaddchnstr</b> - add a <i>curses</i> character string to a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int addchstr(const chtype * chstr);
int waddchstr(WINDOW * win, const chtype * chstr);
int mvaddchstr(int y, int x, const chtype * chstr);
int mvwaddchstr(WINDOW * win, int y, int x,
      const chtype * chstr);
int addchnstr(const chtype * chstr, int n);
int waddchnstr(WINDOW * win, const chtype * chstr, int n);
int mvaddchnstr(int y, int x, const chtype * chstr, int n);
int mvwaddchnstr(WINDOW * win, int y, int x,
      const chtype * chstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>waddchstr</b> copies the string of <i>curses</i> characters <i>chstr</i> to the window <i>win</i>. A null <i>curses</i> character terminates the string. <b>waddchnstr</b> does the same, but copies at most <i>n</i> characters, or as many as possible if <i>n</i> is <b>-1</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p>
<p>Because these functions do not call <b>waddch</b>(3NCURSES) internally, they are faster than <b>waddstr</b>(3NCURSES) and <b>waddnstr</b>(3NCURSES). On the other hand, they</p>
<ul> <li>do not treat the backspace, carriage return, or line feed characters specially;</li> <li>do not represent unprintable characters with <b>unctrl</b>(3NCURSES);</li> <li>do not update the cursor position to follow the last character written; and</li> <li>truncate the string at the window's right margin, rather than wrapping it to the next line and potentially scrolling.</li>
</ul> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li><i>chstr</i> is a null pointer, or</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>waddchnstr</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>SVr3.1 (1987) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>add_wchstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>addstr</b>(3NCURSES)</p>

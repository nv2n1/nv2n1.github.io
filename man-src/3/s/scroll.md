---
title: "scroll(3)"
name: "scroll"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scroll/"
description: "scroll, scrl, wscrl – scroll a curses window"
---

<p><b>scroll</b>, <b>scrl</b>, <b>wscrl</b> - scroll a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int scroll(WINDOW * win);
int scrl(int n);
int wscrl(WINDOW * win, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>scroll</b> scrolls the given window up one line. That is, every visible line we might number <i>i</i> becomes line <i>i</i>-1. <b>wscrl</b> and <b>scrl</b> scroll the specified window or <b>stdscr</b>, respectively, up or down per the sign of <i>n</i>.</p>
<ul> <li>For positive <i>n</i>, line <i>i</i>+<i>n</i> becomes <i>i</i> (scrolling up);</li> <li>for negative <i>n</i>, line <i>i</i>-<i>n</i> becomes <i>i</i> (scrolling down).</li>
</ul>
<p>A line that scrolls beyond the window boundaries disappears; <i>curses</i> populates a new one emerging at the opposite boundary with the background character; see <b>bkgd</b>(3NCURSES) (wide-character API users: <b>bkgrnd</b>(3NCURSES)). As an optimization, if the scrolling region of the window is the entire screen, the physical screen may be scrolled at the same time; see <b>curscr</b>(3NCURSES).</p>
<p>The cursor does not move. These functions perform no operation unless scrolling is enabled for the window via <b>scrollok</b>(3NCURSES).</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li>scrolling is not enabled in the window (as by <b>scrollok</b>(3NCURSES)).</li>
</ul> <h2>NOTES</h2>
<p><b>scroll</b> and <b>scrl</b> may be implemented as macros.</p>
<p>Unusually, there is no <b>wscroll</b> function; <b>scroll</b> behaves as one would expect <b>wscroll</b> to, accepting a <i>WINDOW</i> pointer argument.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>SVr4 indicates that the optimization of physically scrolling immediately if the scroll region is the entire screen “is” performed, not “may be” performed. <i>ncurses</i> deliberately does not guarantee that this occurs, to leave open the possibility of better optimization of multiple scroll actions on the next update.</p>
<p>Neither SVr4 <i>curses</i> nor X/Open Curses specify whether these functions zero the attributes or color pair identifier of the background character. In <i>ncurses</i>, they do not.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>scroll</i>, defining it as a function.</p>
<p>SVr3.1 (1987) added <i>scrl</i> and <i>wscrl</i>, redefining <i>scroll</i> as a macro wrapping the latter.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>outopts</b>(3NCURSES)</p>

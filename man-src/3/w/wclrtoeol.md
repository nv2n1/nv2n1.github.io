---
title: "wclrtoeol(3)"
name: "wclrtoeol"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wclrtoeol/"
description: "erase, werase, clear, wclear, clrtobot, wclrtobot, clrtoeol, wclrtoeol – clear all or part of a curses window"
---

<p><b>erase</b>, <b>werase</b>, <b>clear</b>, <b>wclear</b>, <b>clrtobot</b>, <b>wclrtobot</b>, <b>clrtoeol</b>, <b>wclrtoeol</b> - clear all or part of a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int erase(void);
int werase(WINDOW *win);
int clear(void);
int wclear(WINDOW *win);
int clrtobot(void);
int wclrtobot(WINDOW *win);
int clrtoeol(void);
int wclrtoeol(WINDOW *win);</code></pre><h2>DESCRIPTION</h2> <h3>erase, werase</h3>
<p>The <b>erase</b> and <b>werase</b> routines copy blanks to every position in the window, clearing the screen.</p>
<p>Blanks created by erasure have the current background rendition (as set by <b>wbkgdset</b>(3NCURSES)) merged into them.</p> <h3>clear, wclear</h3>
<p>The <b>clear</b> and <b>wclear</b> routines are like <b>erase</b> and <b>werase</b>, but they also call <b>clearok</b>(3NCURSES), so that the screen is cleared completely on the next call to <b>wrefresh</b> for that window and repainted from scratch.</p> <h3>clrtobot, wclrtobot</h3>
<p>The <b>clrtobot</b> and <b>wclrtobot</b> routines erase from the cursor to the end of screen. That is, they erase all lines below the cursor in the window. Also, the current line to the right of the cursor, inclusive, is erased.</p> <h3>clrtoeol, wclrtoeol</h3>
<p>The <b>clrtoeol</b> and <b>wclrtoeol</b> routines erase the current line to the right of the cursor, inclusive, to the end of the current line.</p> <h2>RETURN VALUE</h2>
<p>All routines return the integer <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In this implementation,</p>
<ul> <li>functions using a window pointer parameter return <b>ERR</b> if it is null</li> <li><b>wclrtoeol</b> returns an error if the cursor position is about to wrap.</li>
</ul> <h2>NOTES</h2>
<p><b>erase</b>, <b>werase</b>, <b>clear</b>, <b>wclear</b>, <b>clrtobot</b>, and <b>clrtoeol</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 documentation says that these functions return <i>OK</i> “or a non-negative integer if <i>immedok()</i> is set”, referring to the return value from <i>wrefresh</i>, which in SVr4 returns a count of characters written to the window if its <i>immedok</i> property is set; in <i>ncurses</i>, it does not.</p>
<p>Some historic curses implementations had, as an undocumented feature, the ability to do the equivalent of <b>clearok(..., 1)</b> by saying <b>touchwin(stdscr)</b> or <b>clear(stdscr)</b>. This will not work under <i>ncurses</i>.</p>
<p>This implementation, and others such as Solaris, sets the current position to 0,0 after erasing via <b>werase</b> and <b>wclear</b>. That fact is not documented in other implementations, and may not be true of implementations which were not derived from SVr4 source.</p>
<p>Not obvious from the description, most implementations clear the screen after <b>wclear</b> even for a subwindow or derived window. If you do not want to clear the screen during the next <b>wrefresh</b>, use <b>werase</b> instead.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

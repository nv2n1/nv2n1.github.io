---
title: "wnoutrefresh(3)"
name: "wnoutrefresh"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wnoutrefresh/"
description: "doupdate, redrawwin, refresh, wnoutrefresh, wredrawln, wrefresh – refresh curses windows or lines thereupon"
---

<p><b>doupdate</b>, <b>redrawwin</b>, <b>refresh</b>, <b>wnoutrefresh</b>, <b>wredrawln</b>, <b>wrefresh</b> - refresh <i>curses</i> windows or lines thereupon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int refresh(void);
int wrefresh(WINDOW *win);
int wnoutrefresh(WINDOW *win);
int doupdate(void);
int redrawwin(WINDOW *win);
int wredrawln(WINDOW *win, int beg_line, int num_lines);</code></pre><h2>DESCRIPTION</h2> <h3>refresh, wrefresh</h3>
<p>The <b>refresh</b> and <b>wrefresh</b> routines (or <b>wnoutrefresh</b> and <b>doupdate</b>) must be called to get actual output to the terminal, as other routines merely manipulate data structures. The routine <b>wrefresh</b> copies the named window to the <i>physical screen</i>, taking into account what is already there to do optimizations. The <b>refresh</b> routine is the same, using <b>stdscr</b> as the default window. Unless <b>leaveok</b>(3NCURSES) has been enabled, the physical cursor of the terminal is left at the location of the cursor for that window.</p> <h3>wnoutrefresh, doupdate</h3>
<p>The <b>wnoutrefresh</b> and <b>doupdate</b> routines allow multiple updates with more efficiency than <b>wrefresh</b> alone. In addition to all the window structures, <b>curses</b> keeps two data structures representing the terminal screen:</p>
<ul> <li>a <i>physical screen</i>, describing what is actually on the screen, and</li> <li>a <i>virtual screen</i>, describing what the programmer wants to have on the screen.</li>
</ul>
<p>The routine <b>wrefresh</b> works by</p>
<ul> <li>first calling <b>wnoutrefresh</b>, which copies the named window to the <i>virtual screen</i>, and</li> <li>then calling <b>doupdate</b>, which compares the <i>virtual screen</i> to the <i>physical screen</i> and does the actual update.</li>
</ul>
<p>If the programmer wishes to output several windows at once, a series of calls to <b>wrefresh</b> results in alternating calls to <b>wnoutrefresh</b> and <b>doupdate</b>, causing several bursts of output to the screen. By first calling <b>wnoutrefresh</b> for each window, it is then possible to call <b>doupdate</b> once, resulting in only one burst of output, with fewer total characters transmitted and less CPU time used.</p>
<p>If the <i>win</i> argument to <b>wrefresh</b> is the <i>physical screen</i> (i.e., the global variable <b>curscr</b>), the screen is immediately cleared and repainted from scratch.</p>
<p>The phrase “copies the named window to the virtual screen” above is ambiguous. What actually happens is that all <i>touched</i> (changed) lines in the window are copied to the virtual screen. This affects programs that use overlapping windows; it means that if two windows overlap, you can refresh them in either order and the overlap region will be modified only when it is explicitly changed. (But see the section on <b>PORTABILITY</b> below for a warning about exploiting this behavior.)</p> <h3>wredrawln, redrawwin</h3>
<p>The <b>wredrawln</b> routine indicates to <b>curses</b> that some screen lines are corrupted and should be thrown away before anything is written over them. It touches the indicated lines (marking them changed). The routine <b>redrawwin</b> touches the entire window.</p> <h2>RETURN VALUE</h2>
<p>These routines return the integer <b>ERR</b> upon failure and <b>OK</b></p>
<p>In this implementation</p> <dl> 
<dt><b>wnoutrefresh</b></dt> 
<dd>returns <b>ERR</b> if the window pointer is null, or if the window is really a pad.</dd> 
<dt><b>wredrawln</b></dt> 
<dd>return <b>ERR</b> if the associated call to <b>touchln</b> returns <b>ERR</b>.</dd>
</dl> <h2>NOTES</h2>
<p><b>refresh</b> and <b>redrawwin</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>Whether <b>wnoutrefresh</b> copies to the virtual screen the entire contents of a window or just its changed portions has never been well-documented in historic curses versions (including SVr4). It might be unwise to rely on either behavior in programs that might have to be linked with other curses implementations. Instead, you can do an explicit <b>touchwin</b> before the <b>wnoutrefresh</b> call to guarantee an entire-contents copy anywhere.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

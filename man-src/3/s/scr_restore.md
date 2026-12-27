---
title: "scr_restore(3)"
name: "scr_restore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scr_restore/"
description: "scr_dump, scr_restore, scr_init, scr_set – read/write a curses screen from/to a file"
---

<p><b>scr_dump</b>, <b>scr_restore</b>, <b>scr_init</b>, <b>scr_set</b> - read/write a <i>curses</i> screen from/to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int scr_dump(const char * filename);
int scr_restore(const char * filename);
int scr_init(const char * filename);
int scr_set(const char * filename);</code></pre><h2>DESCRIPTION</h2>
<p><i>curses</i> provides applications the ability to write the contents of the screen to a file and read them back. To read/write a window (rather than the whole screen) from/to a file, use <b>getwin</b>(3NCURSES) and <b>putwin</b>(3NCURSES), respectively.</p> <h3>scr_dump</h3>
<p><b>scr_dump</b> writes to <i>filename</i> the contents of the virtual screen; see <b>curscr</b>(3NCURSES).</p> <h3>scr_restore</h3>
<p><b>scr_restore</b> updates the virtual screen to match the contents of <i>filename</i> (if validly written with <b>scr_dump</b>). <i>curses</i> does not perform a refresh; after making any desired changes, call <b>doupdate</b>(3NCURSES) or similar.</p> <h3>scr_init</h3>
<p><b>scr_init</b> reads <i>filename</i>, using it to initialize <i>curses</i> data structures describing the state of the terminal screen. <i>curses</i> then, if it decides the terminal state is valid, bases its next update of the screen on this information rather than clearing it and starting from scratch.</p>
<p><i>curses</i> regards the terminal as in an invalid state for computation of updates based on the contents of <i>filename</i> if</p>
<ul> <li><i>curses</i> knows that the terminal has been written to since the preceding <b>scr_dump</b> call, or</li> <li>the terminal type supports the <i>terminfo</i> capabilities <b>exit_ca_mode</b> (<b>rmcup</b>) or <b>non_rev_rmcup</b> (<b>nrrmc</b>).</li>
</ul>
<p>Either of the foregoing conditions means that <i>curses</i> cannot assume that the terminal's contents match their representation in <i>filename</i>. The former is due to terminal features (such as <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1)'s “alternate screen”) that couple cursor-positioning mode with a local cache of screen contents. <i>curses</i> cannot know whether the terminal is displaying from that local cache at the time the application calls <b>scr_init</b>, so it makes a pessimistic assumption that a full redraw is required; see subsection “Cursor Motions” of <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5).</p>
<p><b>scr_init</b> could be used after <b>initscr</b>(3NCURSES) or <i><a href="/docs/linux/man/3-system/">system</a></i>(3) to share the screen with another process that has done a <b>scr_dump</b> after <b>endwin</b>(3NCURSES). An application that supports suspending its state on exit and subsequent resumption upon later execution might use <b>scr_dump</b> and <b>scr_init</b> thus.</p> <h3>scr_set</h3>
<p><b>scr_set</b> combines <b>scr_restore</b> and <b>scr_init</b>, synchronizing the contents of <i>filename</i> with the virtual screen. It can be regarded as a screen inheritance function; consider a real-time screen-sharing application.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, each function returns <b>ERR</b> if it cannot open <i>filename</i>. <b>scr_init</b>, <b>scr_restore</b>, and <b>scr_set</b> return <b>ERR</b> if the contents of <i>filename</i> are invalid.</p> <h2>NOTES</h2>
<p><b>scr_init</b>, <b>scr_restore</b>, and <b>scr_set</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 omitted the <i>const</i> qualifiers.</p>
<p>SVr4 documentation describes <i>scr_init</i> such that the dump data is also considered invalid “if the time-stamp of the tty is old” but does not define “old”.</p>
<p>As of 2024, <i>PDCurses</i> provides these functions. NetBSD <i>curses</i> does not.</p>
<p>Other implementations of <i>curses</i> store the window in binary form, which makes the dump dependent upon the <i>curses</i> library's internal data structures. <i>ncurses</i> avoids this drawback by storing the dump in textual form, allowing more flexible use of the data. For instance, the <i>scr_restore</i> of SVr4 <i>curses</i> requires that the dumped window have the same dimensions as the restored window. <i>ncurses</i> uses its <b>wresize</b>(3NCURSES) extension to adjust the restored window size.</p> <h2>HISTORY</h2>
<p>SVr3 (1987) introduced <i>scr_dump</i>, <i>scr_init</i>, and <i>scr_restore</i>. SVr3.1 added <i>scr_set</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>util</b>(3NCURSES), <b><a href="/docs/linux/man/3-system/">system</a></b>(3), <b><a href="/docs/linux/man/5-scr_dump/">scr_dump</a></b>(5), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5), <b>wresize</b>(3NCURSES)</p>

---
title: "winsertln(3)"
name: "winsertln"
section: "3"
letter: "w"
url: "/docs/linux/man/3-winsertln/"
description: "deleteln, wdeleteln, insertln, winsertln, insdelln, winsdelln – delete or insert lines in a curses window"
---

<p><b>deleteln</b>, <b>wdeleteln</b>, <b>insertln</b>, <b>winsertln</b>, <b>insdelln</b>, <b>winsdelln</b> - delete or insert lines in a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int deleteln(void);
int wdeleteln(WINDOW * win);
int insertln(void);
int winsertln(WINDOW * win);
int insdelln(int n);
int winsdelln(WINDOW * win, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wdeleteln</b> deletes the line at the cursor in <i>win</i>; all lines below it move up one line. <i>curses</i> then fills the bottom line of <i>win</i> with the background character configured by <b>wbkgdset</b>(3NCURSES) (wide-character API users: <b>wbkgrndset</b>(3NCURSES)). The cursor position does not change.</p>
<p><b>winsertln</b> inserts a new, empty line of characters above the line at the cursor in <i>win</i>, shifting the existing lines down by one. The content of the window's bottom line is lost; <i>curses</i> fills the new line with the background character. The cursor position does not change.</p>
<p><b>winsdelln</b> inserts or deletes <i>n </i>lines in <i>win</i> as <i>n</i> is positive or negative, respectively, as if by repeatedly calling <b>winsertln</b> or <b>wdeleteln</b>. <b>winsdelln(</b>...<b>, 0)</b> performs no operation.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they fail if <i>win</i> is <i>NULL</i>.</p> <h2>NOTES</h2>
<p>All of these functions except <b>winsdelln</b> may be implemented as macros.</p>
<p>These functions do not require the terminal to possess hardware line deletion or insertion capabilities. Even if available, by default <i>curses</i> does not use them; see <b>idlok</b>(3NCURSES).</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>deleteln</i>, <i>wdeleteln</i>, <i>insertln</i>, and <i>winsertln</i>.</p>
<p>SVr3.1 (1987) added <i>insdelln</i> and <i>winsdelln</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES)</p>

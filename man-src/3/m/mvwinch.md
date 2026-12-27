---
title: "mvwinch(3)"
name: "mvwinch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinch/"
description: "inch, winch, mvinch, mvwinch – get a curses character from a window"
---

<p><b>inch</b>, <b>winch</b>, <b>mvinch</b>, <b>mvwinch</b> - get a <i>curses</i> character from a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
chtype inch(void);
chtype winch(WINDOW * win);
chtype mvinch(int y, int x);
chtype mvwinch(WINDOW * win, int y, int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>winch</b> returns the <i>curses</i> character, including its attributes and color pair identifier, at the cursor position in the window <i>win</i>. Subsection “Video Attributes” of <b>attron</b>(3NCURSES) explains how to extract these data from a <i>chtype</i>. <b>ncurses</b>(3NCURSES) describes the variants of this function.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if <i>win</i> is <i>NULL</i>.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>inch</b>, <b>mvinch</b>, and <b>mvwinch</b> may be implemented as macros.</p>
<p>These functions do not fail if the window contains cells of <i>curses</i> complex characters; that is, if they contain characters with codes wider than eight bits (or greater than 255 as an unsigned decimal integer). They instead extract only the low-order eight bits of the character code from the cell.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>The original <i>curses</i> in 4BSD (1980) defined <i>winch</i> as a macro accessing the <i>WINDOW</i> structure member representing character cell data, at that time a <i>char</i>, containing only a 7-bit ASCII character code and a “standout“ attribute bit, the only one the library supported.</p>
<p>SVr2 <i>curses</i> (1984) extended this approach, widening the character code to eight bits and permitting several attributes to be combined with it by storing them together in a <i>chtype</i>, an alias of <i>unsigned short</i>. Because a macro was used, its value was not type-checked as a function return value could have been. Goodheart documented SVr3 (1987) <i>winch</i> as returning an <i>int</i>. SVr3.1's (1987) <i>chtype</i> became an alias of <i>unsigned long</i>, using 16 bits for the character code and widening the type in practical terms to 32 bits, as 64-bit Unix systems were not yet in wide use, and fixed-width integral types would not be standard until ISO C99. SVr3.2 (1988) added a 6-bit color pair identifier alongside the attributes.</p> <h2>SEE ALSO</h2>
<p><b>in_wch</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>instr</b>(3NCURSES)</p>

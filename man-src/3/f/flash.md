---
title: "flash(3)"
name: "flash"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flash/"
description: "beep, flash – ring the (visual) bell of the terminal with curses"
---

<p><b>beep</b>, <b>flash</b> - ring the (visual) bell of the terminal with <i>curses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int beep(void);
int flash(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>beep</b> and <b>flash</b> alert the terminal user: the former by sounding the terminal's audible alarm, and the latter by visibly attracting attention. Commonly, a terminal implements a visual bell by momentarily reversing the character foreground and background colors on the entire display; even a monochrome device can do this. These functions each attempt the other alert type if the one requested is unavailable. If neither is available, <i>curses</i> performs no action. Nearly all terminals have an audible alert mechanism such as a bell or piezoelectric buzzer, but only some can flash the screen.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, <b>beep</b> and <b>flash</b> return <b>OK</b> if the terminal type supports the corresponding capability: <b>bell</b> (<b>bel</b>) for <b>beep</b> and <b>flash_screen</b> (<b>flash</b>) for <b>flash</b>. Otherwise they return <b>ERR</b>.</p> <h2>EXTENSIONS</h2>
<p>In <i>ncurses</i>, these functions can return <b>ERR</b>.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>On SVr4 <i>curses</i>, they always return <i>OK</i>, and X/Open Curses specifies them as doing so.</p> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced <i>beep</i> and <i>flash</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

---
title: "is_linetouched(3)"
name: "is_linetouched"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_linetouched/"
description: "touchwin, touchline, untouchwin, wtouchln, is_linetouched, is_wintouched – control terminal output refresh in a curses window"
---

<p><b>touchwin</b>, <b>touchline</b>, <b>untouchwin</b>, <b>wtouchln</b>, <b>is_linetouched</b>, <b>is_wintouched</b> - control terminal output refresh in a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int touchline(WINDOW *win, int start, int count);
int touchwin(WINDOW *win);
int wtouchln(WINDOW *win, int y, int n, int changed);
int untouchwin(WINDOW *win);
bool is_linetouched(WINDOW *win, int line);
bool is_wintouched(WINDOW *win);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>touchwin</b> and <b>touchline</b> routines throw away all optimization information about which parts of the window have been touched, by pretending that the entire window has been drawn on. This is sometimes necessary when using overlapping windows, since a change to one window affects the other window, but the records of which lines have been changed in the other window do not reflect the change. The routine <b>touchline</b> only pretends that <i>count</i> lines have been changed, beginning with line <i>start</i>.</p>
<p>The <b>untouchwin</b> routine marks all lines in the window as unchanged since the last call to <b>wrefresh</b>.</p>
<p>The <b>wtouchln</b> routine makes <i>n</i> lines in the window, starting at line <i>y</i>, look as if they have (<i>changed</i><b>=1</b>) or have not (<i>changed</i><b>=0</b>) been changed since the last call to <b>wrefresh</b>.</p>
<p>The <b>is_linetouched</b> and <b>is_wintouched</b> routines return <b>TRUE</b> if the specified line/window was modified since the last call to <b>wrefresh</b>; otherwise they return <b>FALSE</b>. In addition, <b>is_linetouched</b> returns <b>ERR</b> if <i>line</i> is not valid for the given window.</p> <h2>RETURN VALUE</h2>
<p>Functions returning integers return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>In <i>ncurses</i>,</p> <dl> 
<dt><b>is_linetouched</b></dt> 
<dd>returns <b>ERR</b> if the window pointer is null, or if the line number is outside the window boundaries.</dd>
<dd>The constant <b>ERR</b> is distinct from <b>TRUE</b> and <b>FALSE</b>, which are the normal return values of this function. Because the function returns a <b>bool</b>, returning <b>ERR</b> (which is neither <b>TRUE</b> nor <b>FALSE</b>) may not be supported by the compiler.</dd> 
 
<dd>To provide error-checking and also match the X/Open function prototype, the <b>ERR</b> is provided by a macro named <b>is_linetouched</b>. The actual function returns <b>FALSE</b> when it detects an error.</dd></dl>
<dl> 
<dt><b>wtouchln</b></dt> 
<dd>returns <b>ERR</b> if the window pointer is null, or if the line number is outside the window boundaries.</dd>
</dl> <h2>NOTES</h2>
<p>All of these functions except <b>wtouchln</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value except where “otherwise noted” as “an integer value other than <i>ERR</i>”.</p>
<p>SVr4 does not check <i>win</i> to ensure that it is not a null pointer.</p> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced <i>touchwin</i>,</p>
<p>SVr3 (1987) added <i>touchline</i>. SVr3.1 later that year supplied <i>is_linetouched</i>, <i>is_wintouched</i>, <i>untouchwin</i>, and <i>wtouchln</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

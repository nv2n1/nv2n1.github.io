---
title: "pnoutrefresh(3)"
name: "pnoutrefresh"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pnoutrefresh/"
description: "newpad, subpad, prefresh, pnoutrefresh, pechochar, pecho_wchar – create and display curses pads"
---

<p><b>newpad</b>, <b>subpad</b>, <b>prefresh</b>, <b>pnoutrefresh</b>, <b>pechochar</b>, <b>pecho_wchar</b> - create and display <i>curses</i> pads</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
WINDOW *newpad(int nlines, int ncols);
WINDOW *subpad(WINDOW *parent, int nlines, int ncols,
      int begin_y, int begin_x);
int prefresh(WINDOW *pad, int pminrow, int pmincol,
      int sminrow, int smincol, int smaxrow, int smaxcol);
int pnoutrefresh(WINDOW *pad, int pminrow, int pmincol,
      int sminrow, int smincol, int smaxrow, int smaxcol);
int pechochar(WINDOW *pad, chtype ch);
int pecho_wchar(WINDOW *pad, const cchar_t *wch);</code></pre><h2>DESCRIPTION</h2>
<p>A <i>curses</i> <i>pad</i> is like a window, except that it is not restricted by the screen size, and is not necessarily associated with a particular part of the screen. Pads can be used when a large window is needed, only part of which is to be visible on the screen. Pads are not automatically refreshed by scrolling or input-echoing operations.</p>
<p>Pads cannot be refreshed with <b>wrefresh</b>(3NCURSES); use <b>prefresh</b> or <b>pnoutrefresh</b> instead.</p> <h3>newpad</h3>
<p><b>newpad</b> creates and returns a pointer to a new pad data structure with the given number of lines, <i>nlines</i>, and columns, <i>ncols</i>.</p> <h3>subpad</h3>
<p><b>subpad</b> creates and returns a pointer to a subwindow within a pad with the given number of lines, <i>nlines</i>, and columns, <i>ncols</i>. Unlike <b>subwin</b>(3NCURSES), which uses screen coordinates, the new pad is placed at position (<i>begin_y</i>, <i>begin_x</i>) relative to its parent. Thus, changes made to one pad can affect both. When operating on a subpad, it is often necessary to call <b>touchwin</b>(3NCURSES) or <b>touchline</b>(3NCURSES) on <i>parent</i> before calling <b>prefresh</b>.</p> <h3>prefresh, pnoutrefresh</h3>
<p><b>prefresh</b> and <b>pnoutrefresh</b> are analogous to <b>wrefresh</b>(3NCURSES) and <b>wnoutrefresh</b>(3NCURSES) except that they operate on pads rather than windows. They require additional parameters are needed to indicate what portions of the pad and screen are involved.</p>
<ul> <li><i>pminrow</i> and <i>pmincol</i> specify the upper left-hand corner of a rectangular view of the pad.</li> <li><i>sminrow</i>, <i>smincol</i>, <i>smaxrow</i>, and <i>smaxcol</i> specify the vertices of the rectangle to be displayed on the screen.</li>
</ul>
<p>The lower right-hand corner of the rectangle to be displayed in the pad is calculated from the screen coordinates, since the rectangles must be the same size. Both rectangles must be entirely contained within their respective structures. <i>curses</i> treats negative values of any of these parameters as zero.</p> <h3>pechochar</h3>
<p><b>pechochar</b> is functionally equivalent to calling <b>waddch</b>(3NCURSES) followed by <b>prefresh</b>. It suggests to the <i>curses</i> optimizer that only a single character is being output; a considerable performance benefit may be thus enjoyed. The location of the character <i>ch</i> written to the pad is used to populate the arguments to <b>prefresh</b>.</p> <h3>pecho_wchar</h3>
<p><b>pecho_wchar</b> is functionally equivalent to calling <b>wadd_wch</b>(3NCURSES) followed by <b>prefresh</b>. It suggests to the <i>curses</i> optimizer that only a single wide character is being output; a considerable performance benefit may be thus enjoyed. The location of the character <i>wch</i> written to the pad is used to populate the arguments to <b>prefresh</b>.</p> <h2>RETURN VALUE</h2>
<p>Functions that return an integer return <b>ERR</b> upon failure and <b>OK</b> upon successful completion.</p>
<p>Functions that return pointers return a null pointer on failure.</p>
<p>In this implementation</p> <dl> 
<dt><b>prefresh </b>and <b>pnoutrefresh</b></dt> 
<dd>return <b>ERR</b> if the window pointer is null, or if the window is not really a pad or if the area to refresh extends off-screen or if the minimum coordinates are greater than the maximum.</dd> 
<dt><b>pechochar</b></dt> 
<dd>returns <b>ERR</b> if the window is not really a pad, and the associated call to <b>wechochar</b> returns <b>ERR</b>.</dd> 
<dt><b>pecho_wchar</b></dt> 
<dd>returns <b>ERR</b> if the window is not really a pad, and the associated call to <b>wecho_wchar</b> returns <b>ERR</b>.</dd>
</dl> <h2>NOTES</h2>
<p><b>pechochar</b> may be implemented as a macro.</p>
<p><i>curses</i> documentation is traditionally averse to motivating the term “pad”. The Apollo Aegis workstation operating system (<i>circa</i> 1981) supported a graphical pad feature.</p>
<ul> <li>These graphical pads could be much larger than the computer's display.</li> <li>The read-only output from a command could be scrolled back to inspect and select text from the pad.</li>
</ul>
<p>The two uses may be related.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>The behavior of <i>subpad</i> if the parent window is not a pad is undocumented, and is not checked by the vendor Unix implementations.</p>
<dl> 
<dt>•</dt> 
<dd>SVr4 <i>curses</i>'s <i>newpad</i> sets a flag in the <i>WINDOW</i> structure indicating that the window is a pad.</dd>
<dd>However, it uses this information only in <i>waddch</i> (to decide if it should call <i>wrefresh</i>) and <i>wscrl</i> (to avoid scrolling a pad); its <i>wrefresh</i> does not check it to ensure that a pad is properly updated.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Solaris <i>xcurses</i> checks whether a window is a pad in its <i>wnoutrefresh</i>, returning <i>ERR</i> in that case.</dd>
<dd>However, it sets the flag on subwindows only if the parent window is a pad. Its <i>newpad</i> does not set this information. Consequently, the check never fails.</dd> 
 
<dd>It makes no comparable check in <i>pnoutrefresh</i> — though interestingly enough, a comment in the source code states that the lack of a check was an MKS extension.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>NetBSD 7 <i>curses</i> sets a flag in the <i>WINDOW</i> structure for <i>newpad</i> and <i>subpad</i>, aiding itself to distinguish between <i>wnoutrefresh</i> and <i>pnoutrefresh</i>.</dd>
<dd>It does not check for the case where a subwindow is created in a pad using <i>subwin</i> or <i>derwin</i>.</dd> 
 
<dd>Its <i>dupwin</i> returns a regular window when duplicating a pad. Likewise, its <i>getwin</i> always returns a window, even if the saved data was from a pad.</dd></dl>
<p><i>ncurses</i>:</p>
<ul> <li>sets a flag in the <i>WINDOW</i> structure for <i>newpad</i> and <i>subpad</i>,</li> <li>allows a <i>subwin</i> or <i>derwin</i> call to succeed having a pad parent by forcing the subwindow to be a pad,</li> <li>checks in both <i>wnoutrefresh</i> and <i>pnoutrefresh</i> to ensure that pads and windows are handled distinctly, and</li> <li>ensures that <i>dupwin</i> and <i>getwin</i> treat pads versus windows consistently.</li>
</ul> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced <i>newpad</i>, <i>prefresh</i>, and <i>pnoutrefresh</i>, documenting them in a single line each.</p>
<p>SVr3 (1987) added <i>subpad</i> and <i>pechochar</i>, and provided more extensive documentation.</p>
<p>The System V Interface Definition, Version 4 (1995), specified a function named <i>pechowchar</i>. This was a later addition to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). It differs from X/Open's later <i>pecho_wchar</i> in that its <i>wstr</i> parameter was a <i>chtype</i> instead of a <i>wchar_t</i>, and was not <i>const</i>-qualified.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>touch</b>(3NCURSES)</p>

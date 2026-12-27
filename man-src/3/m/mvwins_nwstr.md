---
title: "mvwins_nwstr(3)"
name: "mvwins_nwstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwins_nwstr/"
description: "ins_wstr, wins_wstr, mvins_wstr, mvwins_wstr, ins_nwstr, wins_nwstr, mvins_nwstr, mvwins_nwstr – insert a wide-character string in a curses window"
---

<p><b>ins_wstr</b>, <b>wins_wstr</b>, <b>mvins_wstr</b>, <b>mvwins_wstr</b>, <b>ins_nwstr</b>, <b>wins_nwstr</b>, <b>mvins_nwstr</b>, <b>mvwins_nwstr</b> - insert a wide-character string in a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int ins_wstr(const wchar_t * wstr);
int wins_wstr(WINDOW * win, const wchar_t * wstr);
int mvins_wstr(int y, int x, const wchar_t * wstr);
int mvwins_wstr(WINDOW * win, int y, int x,
      const wchar_t * wstr);
int ins_nwstr(const wchar_t * wstr, int n);
int wins_nwstr(WINDOW * win, const wchar_t * wstr, int n);
int mvins_nwstr(int y, int x, const wchar_t * wstr, int n);
int mvwins_nwstr(WINDOW * win, int y, int x,
      const wchar_t * wstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wins_wstr</b> inserts a wide-character string <i>wstr</i> before the character at the cursor in window <i>win</i> as if by calling <b>wins_wch</b>(3NCURSES) for each <i>wchar_t</i> in <i>wstr</i>. No line wrapping is performed. Characters to the right of the cursor are shifted right; those at the right edge of the window may be lost. <b>wins_wstr</b> stops inserting if it would have to wrap to the next line to write the next <i>wchar_t</i> in <i>wstr</i>. The cursor position does not change (after moving to (<i>y</i>, <i>x</i>), if specified). <b>wins_nwstr</b> does the same, but inserts at most <i>n</i> wide characters, or as many as possible (up to the end of the line) if <i>n</i> is negative. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if</p>
<ul> <li><i>win</i> is <i>NULL</i>,</li> <li><i>wstr</i> is <i>NULL</i>,</li> <li>the first wide character in <i>wstr</i> is a non-spacing character, or</li> <li>an internal <b>wins_wch</b>(3NCURSES) call returns <b>ERR</b>.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>wins_nwstr</b> may be implemented as macros.</p> <h2>EXTENSIONS</h2>
<p><b>ins_nwstr</b>, <b>wins_nwstr</b>, <b>mvins_nwstr</b>, and <b>mvwins_nwstr</b>'s acceptance of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>X/Open Curses does not specify what happens if a non-spacing character follows a control character.</p>
<p>Issue 4 states that the entire string is inserted if <i>n</i> is less than 1. This is probably an error, because it is inconsistent with other functions such as <i>waddwstr</i>, and differs from the SVr4 <i>curses</i> and Solaris <i>xcurses</i> implementations. Nevertheless, Issue 7 retains the language.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 (1995), specified functions named <i>winswstr</i> and <i>winsnwstr</i> (and the usual variants). These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). They differ from X/Open's later <i>wins_wstr</i> and <i>wins_nwstr</i> in that their <i>wstr</i> parameters are not <i>const</i>-qualified.</p> <h2>SEE ALSO</h2>
<p><b>insstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>ins_wch</b>(3NCURSES), <b>in_wch</b>(3NCURSES)</p>

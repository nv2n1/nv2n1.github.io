---
title: "mvwaddnwstr(3)"
name: "mvwaddnwstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwaddnwstr/"
description: "addwstr, waddwstr, mvaddwstr, mvwaddwstr, addnwstr, waddnwstr, mvaddnwstr, mvwaddnwstr – add a wide-character string to a curses window and advance the cursor"
---

<p><b>addwstr</b>, <b>waddwstr</b>, <b>mvaddwstr</b>, <b>mvwaddwstr</b>, <b>addnwstr</b>, <b>waddnwstr</b>, <b>mvaddnwstr</b>, <b>mvwaddnwstr</b> - add a wide-character string to a <i>curses</i> window and advance the cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int addwstr(const wchar_t * wstr);
int waddwstr(WINDOW * win, const wchar_t * wstr);
int mvaddwstr(int y, int x, const wchar_t * wstr);
int mvwaddwstr(WINDOW * win, int y, int x,
      const wchar_t * wstr);
int addnwstr(const wchar_t * wstr, int n);
int waddnwstr(WINDOW * win, const wchar_t * wstr, int n);
int mvaddnwstr(int y, int x, const wchar_t * wstr, int n);
int mvwaddnwstr(WINDOW * win, int y, int x,
      const wchar_t * wstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>waddwstr</b> writes the characters of the (wide-null-terminated) wide-character string <i>wstr</i> to the window <i>win</i>, as if by constructing a <i>cchar_t</i> for each <i>wchar_t</i> in <i>wstr</i>, then calling <b>wadd_wch</b>(3NCURSES) with the resulting <i>cchar_t</i>. <i>curses</i> processes spacing and non-spacing characters in <i>wstr</i> one at a time. <b>waddnwstr</b> is similar, but writes at most <i>n</i> wide characters. If <i>n</i> is -1, <b>waddnwstr</b> writes the entire wide string. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li><i>wstr</i> is a null pointer,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li>an internal <b>wadd_wch</b>(3NCURSES) call returns <b>ERR</b>.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>waddnwstr</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified functions named <i>waddwstr</i> and <i>waddnwstr</i> (and the usual variants). These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989).</p> <h2>SEE ALSO</h2>
<p><b>addstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>add_wch</b>(3NCURSES), <b>add_wchstr</b>(3NCURSES)</p>

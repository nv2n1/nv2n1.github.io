---
title: "mvwadd_wchnstr(3)"
name: "mvwadd_wchnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwadd_wchnstr/"
description: "add_wchstr, wadd_wchstr, mvadd_wchstr, mvwadd_wchstr, add_wchnstr, wadd_wchnstr, mvadd_wchnstr, mvwadd_wchnstr – add a curses complex character string to a window"
---

<p><b>add_wchstr</b>, <b>wadd_wchstr</b>, <b>mvadd_wchstr</b>, <b>mvwadd_wchstr</b>, <b>add_wchnstr</b>, <b>wadd_wchnstr</b>, <b>mvadd_wchnstr</b>, <b>mvwadd_wchnstr</b> - add a <i>curses</i> complex character string to a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int add_wchstr(const cchar_t * wchstr);
int wadd_wchstr(WINDOW *  win, const cchar_t * wchstr);
int mvadd_wchstr(int y, int x, const cchar_t * wchstr);
int mvwadd_wchstr(WINDOW * win, int y, int x, const cchar_t * wchstr);
int add_wchnstr(const cchar_t * wchstr, int n);
int wadd_wchnstr(WINDOW *  win, const cchar_t * wchstr, int n);
int mvadd_wchnstr(int y, int x, const cchar_t * wchstr, int n);
int mvwadd_wchnstr(WINDOW * win, int y, int x,
      const cchar_t * wchstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wadd_wchstr</b> copies the string of complex characters <i>wchstr</i> to the window <i>win</i>. A null complex character terminates the string. If a complex character does not completely fit at the end of the line, <i>curses</i> fills its remaining cells with the window's background character; see <b>bkgrnd</b>(3NCURSES). <b>wadd_wchnstr</b> does the same, but copies at most <i>n</i> characters, or as many as possible if <i>n</i> is <b>-1</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p>
<p>Because these functions do not call <b>wadd_wch</b>(3NCURSES) internally, they are faster than <b>waddwstr</b>(3NCURSES) and <b>waddnwstr</b>(3NCURSES). On the other hand, they</p>
<ul> <li>do not treat the backspace, carriage return, or line feed characters specially;</li> <li>do not represent unprintable characters with <b>wunctrl</b>(3NCURSES);</li> <li>do not update the cursor position to follow the last character written; and</li> <li>truncate the string at the window's right margin, rather than wrapping it to the next line and potentially scrolling.</li>
</ul> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li><i>wchstr</i> is a null pointer, or</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>wadd_wchnstr</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified functions named <i>waddwchstr</i> and <i>waddwchnstr</i> (and the usual variants). These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). They differed from X/Open's later <i>wadd_wchstr</i> and <i>wadd_wchnstr</i> in that they each took an argument of type <i>wchar_t</i> instead of <i>cchar_t</i>.</p> <h2>SEE ALSO</h2>
<p><b>addchstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>addwstr</b>(3NCURSES), <b>add_wch</b>(3NCURSES)</p>

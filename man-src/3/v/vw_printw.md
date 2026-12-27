---
title: "vw_printw(3)"
name: "vw_printw"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vw_printw/"
description: "printw, wprintw, mvprintw, mvwprintw, vwprintw, vw_printw – write formatted output to a curses window"
---

<p><b>printw</b>, <b>wprintw</b>, <b>mvprintw</b>, <b>mvwprintw</b>, <b>vwprintw</b>, <b>vw_printw</b> - write formatted output to a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int printw(const char *fmt, ...);
int wprintw(WINDOW *win, const char *fmt, ...);
int mvprintw(int y, int x, const char *fmt, ...);
int mvwprintw(WINDOW *win, int y, int x, const char *fmt, ...);
int vw_printw(WINDOW *win, const char *fmt, va_list varglist);
/* obsolete */
int vwprintw(WINDOW *win, const char *fmt, va_list varglist);</code></pre><h2>DESCRIPTION</h2>
<p><b>printw</b>, <b>wprintw</b>, <b>mvprintw</b>, and <b>mvwprintw</b> are analogous to <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3). In effect, the string that would be output by <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) is instead output as though <b>waddstr</b>(3NCURSES) were used with <i>win</i> (or <b>stdscr</b>) as its first argument.</p>
<p><b>vwprintw</b> and <b>vw_printw</b> are analogous to <i><a href="/docs/linux/man/3-vprintf/">vprintf</a></i>(3), and perform a <b>wprintw</b> using a variable argument list. The third argument is a <i>va_list</i>, a pointer to a list of arguments, as defined in <i>stdarg.h</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>In <i>ncurses</i>, failure occurs if the library cannot allocate enough memory for the buffer into which the output is formatted, or if the window pointer <i>win</i> is null.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>No wide character counterpart functions are defined by the “wide” <i>ncurses</i> configuration nor by any standard. To format and write a wide-character string to a <i>curses</i> window, consider using <i><a href="/docs/linux/man/3-swprintf/">swprintf</a></i>(3) and <b>waddwstr</b>(3NCURSES) or similar.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p><i>ncurses</i> defines <b>vw_printw</b> and <b>vwprintw</b> identically to support legacy applications. However, the latter is obsolete.</p>
<ul> <li>X/Open Curses Issue 4 Version 2 (1996), marked <b>vwprintw</b> as requiring <i>varargs.h</i> and “TO BE WITHDRAWN”, and specified <b>vw_printw</b> using the <i>stdarg.h</i> interface.</li> <li>X/Open Curses Issue 5, Draft 2 (December 2007) marked <b>vwprintw</b> (along with <b>vwscanw</b> and the <i>termcap</i> interface) as withdrawn. After incorporating review comments, this became X/Open Curses Issue 7 (2009).</li> <li><i>ncurses</i> provides <b>vwprintw</b>, but marks it as deprecated.</li>
</ul> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>wprintw</i> and its variants. It implemented all as functions, not macros; this initial distribution of <i>curses</i> preceded the ANSI C standard of 1989, prior to which a variadic macro facility was not widely available in the language. <i>printw</i> went unused in Berkeley distributions until 4.1cBSD (1983), which employed it in games. 4BSD's <i>wprintw</i> did not use <i>varargs.h</i>, which had been available since Seventh Edition Unix (1979). In 1991 (a couple of years after SVr4 was generally available, and after the C standard was published), other developers updated the library, using <i>stdarg.h</i> internally in 4.4BSD <i>curses</i>. Even with this improvement, BSD <i>curses</i> did not use function prototypes (nor even declare functions) in <i>curses.h</i> until 1992.</p>
<p>4BSD documented <i>printw</i> and <i>wprintw</i> tersely as “printf on <i>stdscr</i>” and “printf on <i>win</i>”, respectively.</p>
<p>SVr3 summarized the functions in three lines, asserting that they were analogous to <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) and explaining that the string that <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) would write to the standard output stream would instead be output using <i>waddstr</i> to the given window.</p>
<p>SVr3 added <i>vwprintw</i>, describing its third parameter as a <i>va_list</i>, defined in <i>varargs.h</i>, and referred the reader to the manual pages for <i>varargs</i> and <i>vprintf</i> for detailed descriptions.</p>
<p>SVr4 (1989) introduced no new variations of <i>printw</i>, but provided for using either <i>varargs.h</i> or <i>stdarg.h</i> to define the <i>va_list</i> type.</p>
<p>X/Open Curses Issue 4 (1995), defined <i>vw_printw</i> to replace <i>vwprintw</i>, stating that its <i>va_list</i> type is defined in <i>stdarg.h</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>addstr</b>(3NCURSES), <b>scanw</b>(3NCURSES), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3)</p>

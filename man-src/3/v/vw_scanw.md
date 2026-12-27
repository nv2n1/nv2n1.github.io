---
title: "vw_scanw(3)"
name: "vw_scanw"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vw_scanw/"
description: "scanw, wscanw, mvscanw, mvwscanw, vwscanw, vw_scanw – read formatted input from a curses window"
---

<p><b>scanw</b>, <b>wscanw</b>, <b>mvscanw</b>, <b>mvwscanw</b>, <b>vwscanw</b>, <b>vw_scanw</b> - read formatted input from a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int scanw(const char *fmt, ...);
int wscanw(WINDOW *win, const char *fmt, ...);
int mvscanw(int y, int x, const char *fmt, ...);
int mvwscanw(WINDOW *win, int y, int x, const char *fmt, ...);
int vw_scanw(WINDOW *win, const char *fmt, va_list varglist);
/* obsolete */
int vwscanw(WINDOW *win, const char *fmt, va_list varglist);</code></pre><h2>DESCRIPTION</h2>
<p><b>scanw</b>, <b>wscanw</b>, <b>mvscanw</b>, and <b>mvwscanw</b> are analogous to <i><a href="/docs/linux/man/3-scanf/">scanf</a></i>(3). In effect, they call <b>wgetstr</b>(3NCURSES) with <i>win</i> (or <b>stdscr</b>) as its first argument, then attempt conversion of the resulting string with <i><a href="/docs/linux/man/3-vsscanf/">vsscanf</a></i>(3). Fields in the string that do not map to a variable in the <i>fmt</i> parameter are discarded.</p>
<p><b>vwscanw</b> and <b>vw_scanw</b> are analogous to <i><a href="/docs/linux/man/3-vscanf/">vscanf</a></i>(3), and perform a <b>wscanw</b> using a variable argument list. The third argument is a <i>va_list</i>, a pointer to a list of arguments, as defined in <i>stdarg.h</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>ERR</b> upon failure and otherwise a count of successful conversions; this quantity may be zero.</p>
<p>In <i>ncurses</i>, failure occurs if <i><a href="/docs/linux/man/3-vsscanf/">vsscanf</a></i>(3) returns <b>EOF</b>, or if the window pointer <i>win</i> is null.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>No wide character counterpart functions are defined by the “wide” <i>ncurses</i> configuration nor by any standard. They are unnecessary: to retrieve and convert a wide-character string from a <i>curses</i> terminal keyboard, use these functions with the <i><a href="/docs/linux/man/3-scanf/">scanf</a></i>(3) conversions “%lc” and “%ls” for wide characters and strings, respectively.</p>
<p><i>ncurses</i> implements <i><a href="/docs/linux/man/3-vsscanf/">vsscanf</a></i>(3) internally if it is unavailable when the library is configured.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p><i>ncurses</i> defines <b>vw_scanw</b> and <b>vwscanw</b> identically to support legacy applications. However, the latter is obsolete.</p>
<ul> <li>X/Open Curses Issue 4 Version 2 (1996), marked <b>vwscanw</b> as requiring <i>varargs.h</i> and “TO BE WITHDRAWN”, and specified <b>vw_scanw</b> using the <i>stdarg.h</i> interface.</li> <li>X/Open Curses Issue 5, Draft 2 (December 2007) marked <b>vwscanw</b> (along with <b>vwscanw</b> and the <i>termcap</i> interface) as withdrawn. After incorporating review comments, this became X/Open Curses Issue 7 (2009).</li> <li><i>ncurses</i> provides <b>vwscanw</b>, but marks it as deprecated.</li>
</ul>
<p>X/Open Curses Issues 4 and 7 both state that these functions return <b>ERR</b> or <b>OK</b>. This is likely an erratum.</p>
<ul> <li>Since the underlying <i><a href="/docs/linux/man/3-scanf/">scanf</a></i>(3) returns the number of successful conversions, and SVr4 <i>curses</i> was documented to use this feature, this may have been an editorial solecism introduced by X/Open, rather than an intentional change.</li> <li>This implementation retains compatibility with SVr4 <i>curses</i>. As of 2018, NetBSD <i>curses</i> also returns the number of successful conversions. Both <i>ncurses<i></i></i> <i>and NetBSD</i> <i>curses</i> call <i><a href="/docs/linux/man/3-vsscanf/">vsscanf</a></i>(3) to scan the string, which returns <b>EOF</b> on error.</li> <li>Portable applications should test only if the return value is <b>ERR</b>, and not compare it to <b>OK</b>, since that value (zero) might be misleading.</li>
</ul>
<dl> 
 
<dd>One portable way to get useful results would be to use a “%n” conversion at the end of the format string, and check the value of the corresponding variable to determine how many conversions succeeded.</dd>
</dl> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>wscanw</i> and its variants. It implemented all as functions, not macros; this initial distribution of <i>curses</i> preceded the ANSI C standard of 1989, prior to which a variadic macro facility was not widely available. <i>scanw</i> went unused in Berkeley distributions until 4.3BSD-Reno (1990), which employed it in a game. 4BSD's <i>wscanw</i> did not use <i>varargs.h</i>, which had been available since Seventh Edition Unix (1979). In 1991 (a couple of years after SVr4 was generally available, and after the C standard was published), other developers updated the library, using <i>stdarg.h</i> internally in 4.4BSD <i>curses</i>. Even with this improvement, BSD <i>curses</i> did not use function prototypes (nor even declare functions) in <i>curses.h</i> until 1992.</p>
<p>4BSD documented <i>scanw</i> and <i>wscanw</i> tersely as “scanf through <i>stdscr</i>” and “scanf through <i>win</i>”, respectively. SVr3 (1987) stated</p> <p>[t]hese routines correspond to <i>scanf</i>(3S), as do their arguments and return values. <i>wgetstr</i>() is called on the window, and the resulting line is used as input for the scan.</p> <p>SVr3 added <i>vwscanw</i>, describing its third parameter as a <i>va_list</i>, defined in <i>varargs.h</i>, and referred the reader to the manual pages for <i>varargs</i> and <i>vprintf</i> for detailed descriptions. (Because SVr3 documentation does not mention <i>vscanf</i>, the reference to <i>vprintf</i> might not be an error).</p>
<p>SVr4 (1989) introduced no new variations of <i>scanw</i>, but provided for using either <i>varargs.h</i> or <i>stdarg.h</i> to define the <i>va_list</i> type.</p>
<p>X/Open Curses Issue 4 (1995) defined <i>vw_scanw</i> to replace <i>vwscanw</i>, stating that its <i>va_list</i> type is defined in <i>stdarg.h</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>getstr</b>(3NCURSES), <b>printw</b>(3NCURSES), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-vscanf/">vscanf</a></b>(3)</p>

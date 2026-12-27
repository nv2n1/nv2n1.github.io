---
title: "mvwinnwstr(3)"
name: "mvwinnwstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwinnwstr/"
description: "inwstr, winwstr, mvinwstr, mvwinwstr, innwstr, winnwstr, mvinnwstr, mvwinnwstr – get a wide-character string from a curses window"
---

<p><b>inwstr</b>, <b>winwstr</b>, <b>mvinwstr</b>, <b>mvwinwstr</b>, <b>innwstr</b>, <b>winnwstr</b>, <b>mvinnwstr</b>, <b>mvwinnwstr</b> - get a wide-character string from a <i>curses</i> window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int inwstr(wchar_t * wstr);
int winwstr(WINDOW * win, wchar_t * wstr);
int mvinwstr(int y, int x, wchar_t * wstr);
int mvwinwstr(WINDOW * win, int y, int x, wchar_t * wstr);
int innwstr(wchar_t * wstr, int n);
int winnwstr(WINDOW * win, wchar_t * wstr, int n);
int mvinnwstr(int y, int x, wchar_t * wstr, int n);
int mvwinnwstr(WINDOW * win, int y, int x, wchar_t * wstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>winwstr</b> extracts a wide-character string from a <i>curses</i> window <i>win</i>, starting at the cursor and stopping at the end of the line, and stores it in <i>wstr</i>, terminating it with a wide null character and omitting any attributes and color pair identifier that <i>curses</i> associates with each character. <b>winnwstr</b> does the same, but copies at most <i>n</i> wide characters from <i>win</i>. A negative <i>n</i> implies no limit; <b>winnwstr</b> then works like <b>winwstr</b>. <b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>On successful operation, these functions return the count of wide characters copied from <i>win</i> to <i>wstr</i> (not including the wide null terminator), or <b>ERR</b> upon failure. <b>innwstr</b>, <b>winnwstr</b>, <b>mvinnwstr</b>, and <b>mvwinnwstr</b> return <b>ERR</b> if <i>n</i> is insufficiently large to store a complete wide character string. (Recall that a <i>curses</i> complex character can contain multiple wide characters, some of which may be non-spacing.)</p>
<p>In <i>ncurses</i>, these functions return <b>ERR</b> if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li><i>wstr</i> is a null pointer.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>winnwstr</b> may be implemented as macros.</p>
<p>Reading a line that overflows the array pointed to by <i>wstr</i> and its variants causes undefined results. Instead, use the <i>n</i>-infixed functions with a positive <i>n</i> argument no larger than the size of the buffer backing <i>wstr</i>.</p> <h2>EXTENSIONS</h2>
<p><b>innwstr</b>, <b>winnwstr</b>, <b>mvinnwstr</b>, and <b>mvwinnwstr</b>'s acceptance of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>Notwithstanding the foregoing, X/Open Curses Issues 4 and 7 both state that <i>innwstr</i>, <i>winnwstr</i>, <i>mvinnwstr</i>, and <i>mvwinnwstr</i> “fail ... [i]f the array is not large enough to contain any complete characters”. Strictly interpreted, this means that a caller of these functions cannot use their return values to detect truncation of a wide-character string copied from more than one character cell in <i>win</i>. <i>ncurses</i> reports any truncation with <i>ERR</i>.</p>
<p>X/Open Curses specifies <i>inwstr</i>, <i>winwstr</i>, <i>mvinwstr</i>, and <i>mvwinwstr</i> as returning <i>OK</i> rather than a (wide) character count, unlike their non-wide counterparts <i>instr</i>, <i>winstr</i>, <i>mvinstr</i>, and <i>mvwinstr</i>. <i>ncurses</i> regards this inconsistency as an error in the standard.</p> <h2>HISTORY</h2>
<p>The System V Interface Definition, Version 4 (1995), specified <i>winwstr</i> and <i>winnwstr</i> (and the usual variants). These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). Their synopses described each function as taking an argument of type pointer-to-<i>char</i> instead of pointer-to-<i>wchar_t</i>, despite describing them as “returning the string of <i>wchar_t</i> in <i>str</i>”. Presumably this was an error in the System V Interface Definition.</p> <h2>SEE ALSO</h2>
<p><b>instr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>in_wch</b>(3NCURSES), <b>in_wchstr</b>(3NCURSES)</p>

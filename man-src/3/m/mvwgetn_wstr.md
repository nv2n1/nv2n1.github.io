---
title: "mvwgetn_wstr(3)"
name: "mvwgetn_wstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwgetn_wstr/"
description: "get_wstr, getn_wstr, wget_wstr, wgetn_wstr, mvget_wstr, mvgetn_wstr, mvwget_wstr, mvwgetn_wstr – read a wide-character string from a curses terminal keyboard"
---

<p><b>get_wstr</b>, <b>getn_wstr</b>, <b>wget_wstr</b>, <b>wgetn_wstr</b>, <b>mvget_wstr</b>, <b>mvgetn_wstr</b>, <b>mvwget_wstr</b>, <b>mvwgetn_wstr</b> - read a wide-character string from a <i>curses</i> terminal keyboard</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int get_wstr(wint_t * wstr);
int wget_wstr(WINDOW * win, wint_t * wstr);
int mvget_wstr(int y, int x, wint_t * wstr);
int mvwget_wstr(WINDOW * win, int y, int x, wint_t * wstr);
int getn_wstr(wint_t * wstr, int n);
int wgetn_wstr(WINDOW * win, wint_t * wstr, int n);
int mvgetn_wstr(int y, int x, wint_t * wstr, int n);
int mvwgetn_wstr(WINDOW * win, int y, int x, wint_t * wstr, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wget_wstr</b> populates a user-supplied wide-character string buffer <i>wstr</i> by repeatedly calling <b>wget_wch</b>(3NCURSES) with the <i>win</i> argument until a line feed or carriage return character is input. The function</p>
<ul> <li>does not copy the terminating character to <i>wstr</i>;</li> <li>populates <i>wstr</i> with <i>WEOF</i> (as defined in <i>wchar.h</i>) if an end-of-file condition occurs on the input;</li> <li>always terminates the string with a null wide character (after any <i>WEOF</i>);</li> <li>interprets the screen's wide erase and wide kill characters (see <b>erasewchar</b>(3NCURSES) and <b>killwchar</b>(3NCURSES));</li> <li>recognizes function keys only if the screen's keypad option is enabled (see <b>keypad</b>(3NCURSES));</li> <li>treats the function keys <b>KEY_LEFT</b> and <b>KEY_BACKSPACE</b> the same as the wide erase character; and</li> <li>discards function key inputs other than those treated as the wide erase or wide kill characters, calling <b>beep</b>(3NCURSES).</li>
</ul>
<p>The wide erase character replaces the character at the end of the buffer with a null wide character, while the wide kill character does the same for the entire buffer.</p>
<p>If the screen's echo option is enabled (see <b>echo</b>(3NCURSES)), <b>wget_wstr</b> updates <i>win</i> with <b>wadd_wch</b>(3NCURSES). Further,</p>
<ul> <li>the wide erase character and its function key synonyms move the cursor to the left, and</li> <li>the wide kill character returns the cursor to where it was located when <b>wget_wstr</b> was called.</li>
</ul>
<p><b>wgetn_wstr</b> is similar, but reads at most <i>n</i> wide characters, aiding the application to avoid overrunning the buffer to which <i>wstr</i> points. <i>curses</i> ignores an attempt to input more than <i>n</i> wide characters (other than the terminating line feed or carriage return), calling <b>beep</b>(3NCURSES). If <i>n</i> is negative, <b>wgetn_wstr</b> reads up to <i>LINE_MAX</i> wide characters (see <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3)).</p>
<p><b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer,</li> <li><i>wstr</i> is a null pointer, or</li> <li>an internal <b>wget_wch</b>(3NCURSES) call fails.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>wgetn_wstr</b> may be implemented as macros.</p>
<p>Reading input that overruns the buffer pointed to by <i>wstr</i> causes undefined results. Use the <b>n</b>-infixed functions, and allocate sufficient storage for <i>wstr</i> — at least <i>n</i>+1 times <b>sizeof(wchar_t)</b>.</p>
<p>These functions cannot store a <b>KEY_</b> value in <i>wstr</i> because there is no way to distinguish it from a valid <i>wchar_t</i> value.</p>
<p>While these functions conceptually implement a series of calls to <b>wget_wch</b>, they also temporarily change properties of the <i>curses</i> screen to permit simple editing of the input buffer. Each function saves the screen's state, calls <b>nl</b>(3NCURSES), and, if the screen was in canonical (“cooked”) mode, <b>cbreak</b>(3NCURSES). Before returning, it restores the saved screen state. Other implementations differ in detail, affecting which control characters they can accept in the buffer; see section “PORTABILITY” below.</p>
<p>Unlike <b>getstr</b>(3NCURSES) and related functions of <i>ncurses</i>'s non-wide API, these functions do not return <b>KEY_RESIZE</b> if a <i>SIGWINCH</i> event interrupts the function.</p> <h2>EXTENSIONS</h2>
<p><b>getn_wstr</b>, <b>wgetn_wstr</b>, <b>mvgetn_wstr</b>, and <b>mvwgetn_wstr</b>'s handing of negative <i>n</i> values is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>Issue 4 documented these functions as passing an array of <i>wchar_t</i>, but that was an error, conflicting with the following language in the standard.</p> <p>The effect of <i>get_wstr</i>() is as though a series of calls to <i>get_wch</i>() were made, until a newline character, end-of-line character, or end-of-file character is processed.</p> <p><i>get_wch</i> can return a negative value (<i>WEOF</i>), but <i>wchar_t</i> is a unsigned type. All of the vendors implement these functions using <i>wint_t</i>, following the Issue 7 standard.</p>
<p>X/Open Curses Issue 7 is unclear whether the terminating null wide character counts toward the length parameter <i>n</i>. A similar issue affected <i>wgetnstr</i> in Issue 4, Version 2; Issue 7 revised that function's description to address the issue, but not that of <i>wget_nwstr</i>, leaving it ambiguous. <i>ncurses</i> counts the terminator in the length.</p>
<p>X/Open Curses does not specify what happens if the length <i>n</i> is negative.</p>
<ul> <li>For consistency with <i>wgetnstr</i>, <i>ncurses</i> 6.2 uses a limit based on <i>LINE_MAX</i>.</li> <li>Some other implementations (such as Solaris <i>xcurses</i>) do the same, while others (<i>PDCurses</i>) do not permit a negative <i>n</i>.</li> <li>NetBSD 7 <i>curses</i> imitates <i>ncurses</i> 6.1 and earlier, treating a negative <i>n</i> as an unbounded count of wide characters.</li>
</ul>
<p>Implementations vary in their handling of input control characters.</p>
<dl> 
<dt>•</dt> 
<dd>While they may enable the screen's echo option, some do not take it out of raw mode, and may take cbreak mode into account when deciding whether to handle echoing within <i>wgetn_wstr</i> or to rely on it as a side effect of calling <i>wget_wch</i>.</dd>
<dd>Since 1995, <i>ncurses</i> has provided handlers for <i>SIGINTR</i> and <i>SIGQUIT</i> events, which are typically generated at the keyboard with <b>^C</b> and <b>^\</b> respectively. In cbreak mode, those handlers catch a signal and stop the program, whereas other implementations write those characters into the buffer.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Starting with <i>ncurses</i> 6.3 (2021), <i>wgetn_wstr</i> preserves raw mode if the screen was already in that state, allowing one to enter the characters the terminal interprets as interrupt and quit events into the buffer, for consistency with SVr4 <i>curses</i>'s <i>wgetnstr</i>.</dd>
</dl> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified functions named <i>wgetwstr</i> and <i>wgetnwstr</i> (and the usual variants). These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). Except in name, their declarations did not differ from X/Open's later <i>wget_wstr</i> and <i>wgetn_wstr</i> until X/Open Curses Issue 7 (2009) eventually changed the type of the buffer argument to a pointer to <i>wint_t</i>.</p> <h2>SEE ALSO</h2>
<p><b>getstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>get_wch</b>(3NCURSES)</p>

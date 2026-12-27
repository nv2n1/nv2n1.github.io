---
title: "mvwgetnstr(3)"
name: "mvwgetnstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwgetnstr/"
description: "getstr, getnstr, wgetstr, wgetnstr, mvgetstr, mvgetnstr, mvwgetstr, mvwgetnstr – read a character string from curses terminal keyboard"
---

<p><b>getstr</b>, <b>getnstr</b>, <b>wgetstr</b>, <b>wgetnstr</b>, <b>mvgetstr</b>, <b>mvgetnstr</b>, <b>mvwgetstr</b>, <b>mvwgetnstr</b> - read a character string from <i>curses</i> terminal keyboard</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int getstr(char * str);
int wgetstr(WINDOW * win, char * str);
int mvgetstr(int y, int x, char * str);
int mvwgetstr(WINDOW * win, int y, int x, char * str);
int getnstr(char * str, int n);
int wgetnstr(WINDOW * win, char * str, int n);
int mvgetnstr(int y, int x, char * str, int n);
int mvwgetnstr(WINDOW * win, int y, int x, char * str, int n);</code></pre><h2>DESCRIPTION</h2>
<p><b>wgetstr</b> populates a user-supplied string buffer <i>str</i> by repeatedly calling <b>wgetch</b>(3NCURSES) with the <i>win</i> argument until a line feed or carriage return character is input. The function</p>
<ul> <li>does not copy the terminating character to <i>str</i>;</li> <li>always terminates <i>str</i> with a null character;</li> <li>interprets the screen's erase and kill characters (see <b>erasechar</b>(3NCURSES) and <b>killchar</b>(3NCURSES));</li> <li>recognizes function keys only if the screen's keypad option is enabled (see <b>keypad</b>(3NCURSES));</li> <li>treats the function keys <b>KEY_LEFT</b> and <b>KEY_BACKSPACE</b> the same as the erase character; and</li> <li>discards function key inputs other than those treated as the erase or kill characters, calling <b>beep</b>(3NCURSES).</li>
</ul>
<p>If any characters have been written to the input buffer, the erase character replaces the character at the current position in the buffer with a null character, then decrements the position by one; the kill character does the same repeatedly, backtracking to the beginning of the buffer.</p>
<p>If the screen's echo option is enabled (see <b>echo</b>(3NCURSES)), <b>wgetstr</b> updates <i>win</i> with <b>waddch</b>(3NCURSES). Further,</p>
<ul> <li>the erase character and its function key synonyms move the cursor to the left (if not already where it was located when <b>wgetstr</b> was called) and</li> <li>the kill character returns the cursor to where it was located when <b>wgetstr</b> was called.</li>
</ul>
<p><b>wgetnstr</b> is similar, but reads at most <i>n</i> characters, aiding the application to avoid overrunning the buffer to which <i>str</i> points. <i>curses</i> ignores an attempt to input more than <i>n</i> characters (other than the terminating line feed or carriage return), calling <b>beep</b>(3NCURSES). If <i>n</i> is negative, <b>wgetn_wstr</b> reads up to <i>LINE_MAX</i> characters (see <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3)).</p>
<p><b>ncurses</b>(3NCURSES) describes the variants of these functions.</p> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer,</li> <li><i>str</i> is a null pointer, or</li> <li>an internal <b>wgetch</b>(3NCURSES) call fails.</li>
</ul>
<p>Further, in <i>ncurses</i>, these functions return <b>KEY_RESIZE</b> if a <i>SIGWINCH</i> event interrupts the function.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p>All of these functions except <b>wgetnstr</b> may be implemented as macros.</p>
<p>Reading input that overruns the buffer pointed to by <i>str</i> causes undefined results. Use the <b>n</b>-infixed functions, and allocate sufficient storage for <i>str</i> — at least <i>n</i>+1 times <b>sizeof(char)</b>.</p>
<p>While these functions conceptually implement a series of calls to <b>wgetch</b>, they also temporarily change properties of the <i>curses</i> screen to permit simple editing of the input buffer. Each function saves the screen's state, calls <b>nl</b>(3NCURSES), and, if the screen was in canonical (“cooked”) mode, <b>cbreak</b>(3NCURSES). Before returning, it restores the saved screen state. Other implementations differ in detail, affecting which control characters they can accept in the buffer; see section “PORTABILITY” below.</p> <h2>EXTENSIONS</h2>
<p><b>getnstr</b>, <b>wgetnstr</b>, <b>mvgetnstr</b>, and <b>mvwgetnstr</b>'s handing of negative <i>n</i> values is an <i>ncurses</i> extension.</p>
<p>The return value <b>KEY_RESIZE</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them, but indicates that <i>wgetnstr</i> and its variants read “the entire multi-byte sequence associated with a character” and “fail” if <i>n</i> and <i>str</i> together do not describe a buffer “large enough to contain any complete characters”. In <i>ncurses</i>, however, <i>wgetch</i> reads only single-byte characters, so this scenario does not arise.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>SVr3 and early SVr4 <i>curses</i> implementations did not reject function keys; the SVr4 documentation asserted that, like the screen's erase and kill characters, they were</p>

<p>interpreted, as well as any special keys (such as function keys, “home” key, “clear” key, <i>etc.</i>)</p>
<p>without further detail. It lied. The “character” value appended to the string by those implementations was predictable but not useful — being, in fact, the low-order eight bits of the key code's <i>KEY_</i> constant value. (The same language, unchanged except for styling, survived into X/Open Curses Issue 4, Version 2 but disappeared from Issue 7.)</p>
<p>A draft of X/Open Curses Issue 5 (which never saw final release) stated that these functions “read at most <i>n</i> bytes” but did not state whether the terminating null character counted toward that limit. X/Open Curses Issue 7 changed that to say they “read at most <i>n</i>-1 bytes” to allow for the terminating null character. As of 2018, some implementations count it, some do not.</p>
<ul> <li><i>ncurses</i> 6.1 and <i>PDCurses</i> do not count the null character toward the limit, while Solaris and NetBSD <i>curses</i> do.</li> <li>Solaris <i>xcurses</i> offers both behaviors: its wide-character <i>wgetn_wstr</i> reserves room for a wide null character, but its non-wide <i>wgetnstr</i> does not consistently count a null character toward the limit.</li>
</ul>
<p>X/Open Curses does not specify what happens if the length <i>n</i> is negative.</p>
<ul> <li><i>ncurses</i> 6.2 uses <i>LINE_MAX</i> or a larger (system-dependent) value provided by <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3). If neither <i>LINE_MAX</i> nor <i>sysconf</i> is available, <i>ncurses</i> uses the POSIX minimum value for <i>LINE_MAX</i> (2048). In either case, it reserves a byte for the terminating null character.</li> <li>In SVr4 <i>curses</i>, a negative <i>n</i> tells <i>wgetnstr</i> to assume that the caller's buffer is large enough to hold the result; that is, the function then acts like <i>wgetstr</i>. X/Open Curses does not mention this behavior (or anything related to nonpositive <i>n</i> values), however most <i>curses</i> libraries implement it. Most implementations nevertheless enforce an upper limit on the count of bytes they write to the destination buffer <i>str</i>.</li> <li>BSD <i>curses</i> lacked <i>wgetnstr</i>, and its <i>wgetstr</i> wrote to <i>str</i> unboundedly, as did that in SVr2.</li> <li><i>PDCurses</i>, and SVr3 and later, and Solaris <i>curses</i> limit both functions to writing 256 bytes. Other System V-based platforms likely use the same limit.</li> <li>Solaris <i>xcurses</i> limits the write to <i>LINE_MAX</i> bytes (see <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3)).</li> <li>NetBSD 7 <i>curses</i> imposes no particular limit on the length of the write, but does validate <i>n</i> to ensure that it is greater than zero. A comment in NetBSD's source code asserts that SUSv2 specifies this.</li>
</ul>
<p>Implementations vary in their handling of input control characters.</p>
<ul> <li>While they may enable the screen's echo option, some do not take it out of raw mode, and may take cbreak mode into account when deciding whether to handle echoing within <i>wgetnstr</i> or to rely on it as a side effect of calling <i>wgetch</i>.</li> <li>Originally, <i>ncurses</i>, like its progenitor <i>pcurses</i>, had its <i>wgetnstr</i> call <i>noraw</i> and <i>cbreak</i> before accepting input. That may have been done to make function keys work; it is not necessary with modern <i>ncurses</i>.</li>
</ul>
<dl> 
 
<dd>Since 1995, <i>ncurses</i> has provided handlers for <i>SIGINTR</i> and <i>SIGQUIT</i> events, which are typically generated at the keyboard with <b>^C</b> and <b>^\</b> respectively. In cbreak mode, those handlers catch a signal and stop the program, whereas other implementations write those characters into the buffer.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Starting with <i>ncurses</i> 6.3 (2021), <i>wgetnstr</i> preserves raw mode if the screen was already in that state, allowing one to enter the characters the terminal interprets as interrupt and quit events into the buffer, for better compatibility with SVr4 <i>curses</i>.</dd>
</dl> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>wgetstr</i> along with its variants.</p>
<p>SVr3.1 (1987) added <i>wgetnstr</i>, but none of its variants.</p>
<p>X/Open Curses Issue 4 (1995) specified <i>getnstr</i>, <i>mvgetnstr</i>, and <i>mvwgetnstr</i>.</p> <h2>SEE ALSO</h2>
<p><b>get_wstr</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>getch</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>termattrs</b>(3NCURSES),</p>

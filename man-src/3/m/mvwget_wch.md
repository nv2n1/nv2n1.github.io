---
title: "mvwget_wch(3)"
name: "mvwget_wch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwget_wch/"
description: "get_wch, wget_wch, mvget_wch, mvwget_wch, unget_wch – get (or push back) a wide character from curses terminal keyboard buffer"
---

<p><b>get_wch</b>, <b>wget_wch</b>, <b>mvget_wch</b>, <b>mvwget_wch</b>, <b>unget_wch</b> - get (or push back) a wide character from <i>curses</i> terminal keyboard buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int get_wch(wint_t * wch);
int wget_wch(WINDOW * win, wint_t * wch);
int mvget_wch(int y, int x, wint_t * wch);
int mvwget_wch(WINDOW * win, int y, int x, wint_t * wch);
int unget_wch(const wchar_t wc);</code></pre><h2>DESCRIPTION</h2> <h3>Reading Characters</h3>
<p><b>wget_wch</b> gathers a key event from the terminal input stream associated with a <i>curses</i> window <i>win</i>, returning <b>OK</b> if a wide character is read, <b>KEY_CODE_YES</b> if a function key is read, and <b>ERR</b> if no key event is available. <b>ncurses</b>(3NCURSES) describes the variants of this function.</p>
<p>When input is pending, <b>wget_wch</b> stores an integer identifying the key event in <i>wch</i>; for alphanumeric and punctuation keys, this value corresponds to the character encoding used by the terminal. Use of the control key as a modifier, by holding it down while pressing and releasing another key, often results in a distinct code. The behavior of other keys depends on whether <i>win</i> is in keypad mode; see subsections “Keypad Mode” and “Key Codes” in <b>getch</b>(3NCURSES).</p>
<p>If no input is pending, then if the no-delay flag is set in the window (see <b>nodelay</b>(3NCURSES)), the function returns <b>ERR</b>; otherwise, <i>curses</i> waits until the terminal has input. If <b>cbreak</b>(3NCURSES) or <b>raw</b>(3NCURSES) has been called, this happens after one character is read. If <b>nocbreak</b>(3NCURSES) or <b>noraw</b>(3NCURSES) has been called, it occurs when the next newline is read. (Because the terminal's canonical or “cooked” mode is line-buffered, multiple <b>wget_wch</b> calls may then be necessary to empty the input queue.) If <b>halfdelay</b>(3NCURSES) has been called, <i>curses</i> waits until input is available or the specified delay elapses.</p>
<p>If <b>echo</b>(3NCURSES) has been called, and the window is not a pad, <i>curses</i> writes the wide character from the input queue to the window (at the cursor position) per the following rules.</p>
<ul> <li>If the wide character matches the terminal's erase character (see <b>erasewchar</b>(3NCURSES)), the cursor moves leftward one position and the new position is erased as if <b>wmove</b>(3NCURSES) and then <b>wdelch</b>(3NCURSES) were called. When the window's keypad mode is enabled (see below), <b>KEY_LEFT</b> and <b>KEY_BACKSPACE</b> are handled the same way.</li> <li><i>curses</i> writes any other wide character to the window, as with <b>wecho_wchar</b>(3NCURSES).</li> <li>If the window <i>win</i> has been moved or modified since the last call to <b>wrefresh</b>(3NCURSES), <i>curses</i> calls <b>wrefresh</b> on it.</li>
</ul>
<p>If the wide character is a carriage return and <b>nl</b>(3NCURSES) has been called, <b>wget_wch</b> stores the wide character code for line feed in <i>wch</i> instead.</p> <h3>Ungetting Characters</h3>
<p><b>unget_wch</b> places <i>wc</i> into the input queue to be retrieved by the next call to <b>wget_wch</b>. A single input queue serves all windows associated with the screen.</p> <h2>RETURN VALUE</h2>
<p><b>wget_wch</b> returns <b>OK</b> when it reads a wide character, <b>KEY_CODE_YES</b> when it reads a function key code, and <b>ERR</b> on failure. <b>wget_wch</b> fails if its timeout expires without any data arriving, which cannot happen if <b>nodelay</b>(3NCURSES) is in effect on the window.</p>
<p>In <i>ncurses</i>, <b>wget_wch</b> also fails if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer,</li> <li>the terminal input stream is closed, in which case <i>errno</i> is set to <i>EBADF</i>, or</li> <li>execution was interrupted by a signal, in which case <i>errno</i> is set to <i>EINTR</i>.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p>
<p><b>unget_wch</b> returns <b>OK</b> on success and <b>ERR</b> on failure. In <i>ncurses</i>, <b>unget_wch</b> fails if</p>
<ul> <li>the <i>curses</i> screen has not been initialized, or</li> <li>there is no more room in the input queue.</li>
</ul> <h2>NOTES</h2>
<p>See the “NOTES” section of <b>wgetch</b>(3NCURSES).</p>
<p>All of these functions except <b>wget_wch</b> and <b>unget_wch</b> may be implemented as macros.</p>
<p>Unlike <b>wgetch</b>(3NCURSES), <b>wget_wch</b> stores the value of the input character in an additional <i>wch</i> parameter instead of the return value.</p>
<p>Unlike <b>ungetch</b>, <b>unget_wch</b> cannot distinguish function key codes from conventional character codes. An application can overcome this limitation by pushing function key codes with <b>ungetch</b> and subsequently checking the return value of <b>wget_wch</b> for a match with <b>KEY_CODE_YES</b>.</p> <h2>EXTENSIONS</h2>
<p>See the “EXTENSIONS” section of <b>wgetch</b>(3NCURSES).</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>See the “PORTABILITY” section of <b>wgetch</b>(3NCURSES) regarding the interaction of <i>wget_wch</i> with signal handlers.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition Version 4 of the same year specified functions named <i>wgetwch</i> (with its variants) <i>ungetwch</i>. These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). They differ from X/Open's later <i>wget_wch</i> and <i>unget_wch</i> in that <i>wgetwch</i> takes no <i>wch</i> argument, but returns the (wide) key code as an <i>int</i> (with no provision for distinguishing a character code from a function key code); and <i>ungetwch</i> takes a non-<i>const</i> <i>int</i> argument.</p> <h2>SEE ALSO</h2>
<p><b>getch</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>add_wch</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>move</b>(3NCURSES), <b>refresh</b>(3NCURSES)</p>

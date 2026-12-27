---
title: "reset_shell_mode(3)"
name: "reset_shell_mode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reset_shell_mode/"
description: "def_prog_mode, def_shell_mode, reset_prog_mode, reset_shell_mode, resetty, savetty, getsyx, setsyx, curs_set, mvcur, napms, ripoffline – low-level curses routines"
---

<p><b>def_prog_mode</b>, <b>def_shell_mode</b>, <b>reset_prog_mode</b>, <b>reset_shell_mode</b>, <b>resetty</b>, <b>savetty</b>, <b>getsyx</b>, <b>setsyx</b>, <b>curs_set</b>, <b>mvcur</b>, <b>napms</b>, <b>ripoffline</b> - low-level <i>curses</i> routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int def_prog_mode(void);
int def_shell_mode(void);
int reset_prog_mode(void);
int reset_shell_mode(void);
int resetty(void);
int savetty(void);
void getsyx(int y, int x);
void setsyx(int y, int x);
int curs_set(int visibility);
int mvcur(int oldrow, int oldcol, int newrow, int newcol);
int napms(int ms);
int ripoffline(int line, int (*init)(WINDOW *, int));</code></pre><h2>DESCRIPTION</h2>
<p>The following routines give low-level access to various <b>curses</b> capabilities. These routines typically are used inside library routines.</p> <h3>def_prog_mode, def_shell_mode</h3>
<p>The <b>def_prog_mode</b> and <b>def_shell_mode</b> routines save the current terminal modes as the “program” (in <b>curses</b>) or “shell” (not in <b>curses</b>) state for use by the <b>reset_prog_mode</b> and <b>reset_shell_mode</b> routines. This is done automatically by <b>initscr</b>. There is one such save area for each screen context allocated by <b>newterm</b>.</p> <h3>reset_prog_mode, reset_shell_mode</h3>
<p>The <b>reset_prog_mode</b> and <b>reset_shell_mode</b> routines restore the terminal to “program” (in <b>curses</b>) or “shell” (out of <b>curses</b>) state. These are done automatically by <b>endwin</b>(3NCURSES) and, after an <b>endwin</b>, by <b>doupdate</b>, so they normally are not called.</p> <h3>resetty, savetty</h3>
<p>The <b>resetty</b> and <b>savetty</b> routines save and restore the state of the terminal modes. <b>savetty</b> saves the current state in a buffer and <b>resetty</b> restores the state to what it was at the last call to <b>savetty</b>.</p> <h3>getsyx</h3>
<p><b>getsyx</b> stores the coordinates of virtual screen (<b>newscr</b>) cursor in <i>y</i> and <i>x</i>. If <b>newscr</b>'s <b>leaveok</b>(3NCURSES) output option is <b>TRUE</b>, <b>getsyx</b> stores <b>-1</b> in both <i>y</i> and <i>x</i>. If lines have been removed from the top of the screen using <b>ripoffline</b>, <i>y</i> includes these lines; therefore, <i>y</i> and <i>x</i> populated by <b>getsyx</b> should be used only as arguments for <b>setsyx</b>.</p>
<p>Few applications use this feature; most call <b>getyx</b>(3NCURSES) instead.</p> <h3>setsyx</h3>
<p><b>setsyx</b> sets the virtual screen (<b>newscr</b>) cursor location to (<i>y</i>, <i>x</i>). <b>setsyx(-1, -1)</b> is equivalent to <b>leaveok(newscr, TRUE)</b>.</p>
<p><b>getsyx</b> and <b>setsyx</b> are designed to be used by a function that manipulates <i>curses</i> windows but seeks to avoid changing the cursor position. Such a function would first call <b>getsyx</b>, modify its windows' content, call <b>wnoutrefresh</b>(3NCURSES) on them, call <b>setsyx</b>, then call <b>doupdate</b>(3NCURSES).</p>
<p>Few applications use this feature; most call <b>wmove</b>(3NCURSES) instead.</p> <h3>curs_set</h3>
<p><b>curs_set</b> adjusts the cursor visibility to “invisible”, “visible”, “very visible”, as its argument is <b>0</b>, <b>1</b>, or <b>2</b>, respectively. It returns the previous <i>visibility</i> if the requested one is supported, and <b>ERR</b> otherwise.</p> <h3>mvcur</h3>
<p><b>mvcur</b> provides low-level cursor motion. It takes effect immediately, rather than at the next refresh. Unlike the other low-level output functions, which either write to the standard output stream or are passed a function pointer to perform output, <b>mvcur</b> uses a file descriptor derived from the output stream parameter of <b>newterm</b>(3NCURSES).</p>
<p>One application of <b>mvcur</b> accompanies the temporary use of another program to write to the terminal screen. For example, first call <b>refresh</b>(3NCURSES) to ensure that the screen and the library's model of it are up to date; then call <b>reset_shell_mode</b>; write to the screen with the external application; call <b>reset_prog_mode</b>; and finally call <b>mvcur(</b>...<b>,</b> ...<b>,</b> <b>-1, -1)</b> to move the terminal cursor to where <i>curses</i> thinks it is, since the library has no knowledge of how the external application moved it.</p> <h3>napms</h3>
<p><b>napms</b> sleeps for <i>ms</i> milliseconds. If <i>ms</i> exceeds 30,000 (thirty seconds), <i>ncurses</i> caps it at that value.</p> <h3>ripoffline</h3>
<p><b>ripoffline</b> provides access to the same facility that <b>slk_init</b>(3NCURSES) uses to reduce the size of the screen. The application must call <b>ripoffline</b> before <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES) so that the latter functions prepare a <b>stdscr</b> of the correct size.</p>
<ul> <li>If <i>line</i> is positive, <b>ripoffline</b> removes a line from the top of what will become <b>stdscr</b>.</li> <li>If <i>line</i> is negative, <b>ripoffline</b> removes a line from the bottom of what will become <b>stdscr</b>.</li>
</ul>
<p>When <b>initscr</b> initializes <i>curses</i>, it calls the <i>init</i> function supplied to <b>ripoffline</b> by the application with two arguments:</p>
<ul> <li>a pointer to the one-line <i>WINDOW</i> that it allocates, and</li> <li>an integer with the number of columns in the window.</li>
</ul>
<p>Inside this <i>init</i> function, the values of the integer variables <b>LINES</b> and <b>COLS</b> (see <b>curses_variables</b>(3NCURSES)) are not guaranteed to be reliable; it must not call <b>wrefresh</b>(3NCURSES) or <b>doupdate</b>(3NCURSES). A <b>wnoutrefresh</b>(3NCURSES) call is permissible.</p>
<p><b>ripoffline</b> can be called up to five times before <b>initscr</b> or <b>newterm</b>.</p> <h2>RETURN VALUE</h2>
<p>Except for <b>curs_set</b>, these functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p><b>curs_set</b> returns the previous cursor visibility, and returns <b>ERR</b> if the terminal type does not support the requested <i>visibility</i>.</p>
<p><b>napms</b> always succeeds.</p>
<p><b>mvcur</b> fails if the position (<i>newrow</i>, <i>newcol</i>) is outside the screen boundaries.</p>
<p>In <i>ncurses</i>,</p>
<ul> <li><b>def_prog_mode</b>, <b>def_shell_mode</b>, <b>reset_prog_mode</b>, and <b>reset_shell_mode</b> return <b>ERR</b> if the terminal was not initialized, or if the operating system's function for obtaining terminal settings fails.</li> <li><b>ripoffline</b> returns <b>ERR</b> if the accumulated quantity of ripped-off lines would exceed the maximum (5).</li>
</ul> <h2>NOTES</h2>
<p><b>getsyx</b> is a macro; use of the <b>&amp;</b> operator before its arguments is unnecessary.</p>
<p>The <b>endwin</b> function of both <i>ncurses</i> and SVr4 <i>curses</i> calls <b>curs_set</b> if the latter has previously been called to set the cursor visibility to a value other than normal; that is, either invisible or very visible. There is no way for <i>ncurses</i> to determine the initial cursor visibility to restore it.</p>
<p><i>ncurses</i> imposes a limit of 30 seconds on a delay requested of <b>napms</b>.</p>
<p>While the <i>init</i> function called by <b>ripoffline</b> is specified to return an <i>int</i>, <i>ncurses</i> pays no attention to its return value.</p>
<p>If <b>ripoffline</b> cannot allocate memory for the required <i>WINDOW</i> structure backing the ripped-off line, it stores a null pointer to the <i>WINDOW</i> pointer argument supplied by the <i>init</i> function the application specifies. The application must check this argument for validity after calling <b>initscr</b> and prior to performing <i>curses</i> operations on that window.</p> <h2>EXTENSIONS</h2>
<p>In <i>ncurses</i>, <b>mvcur</b> accepts <b>-1</b> for either or both old coordinates. This value tells <i>ncurses</i> that the old location is unknown, and that it must use only absolute motion, as with the <b>cursor_address</b> (<b>cup</b>) capability, rather than the least costly combination of absolute and relative motion.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>The <i>virtual screen</i> functions <i>setsyx</i> and <i>getsyx</i> are not described in X/Open Curses Issue 4. SVr4 documents each of them as returning an <i>int</i>. This is misleading, as they are macros with no documented semantics for returning values.</p>
<p>All other functions are as described in X/Open Curses. It specifies no error conditions for them, except as described for <i>curs_set</i> in section “RETURN VALUE” above.</p>
<p>The System V Interface Definition, Version 4 (1995), specified all of these functions except <i>curs_set</i> as returning <i>OK</i>.</p>
<p>Older SVr4 man pages warn that the return value of <i>curs_set</i> “is currently incorrect”. This implementation gets it right, but counting on its correctness anywhere else may be unwise.</p>
<p>X/Open Curses specifies <i>ripoffline</i> as returning <i>OK</i> with no possibility of failure (“[c]alls to <i>ripoffline</i> above this limit [five lines] have no effect but report success”).</p>
<p>X/Open Curses notes:</p> <p>After use of <i>mvcur</i>(), the model Curses maintains of the state of the terminal might not match the actual state of the terminal. An application should touch and refresh the window before resuming conventional use of Curses.</p> <p>Both <i>ncurses</i> and SVr4 <i>curses</i> implement <i>mvcur</i> using the <i>SCREEN</i> object allocated in either <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES). X/Open Curses states that the old location must be given for <i>mvcur</i> to accommodate terminals that lack absolute cursor positioning.</p>
<p>If interrupted by a signal, <i>ncurses</i> restarts <i>napms</i>. That, and the limitation to 30 seconds, differ from other implementations.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>scr_dump</b>(3NCURSES), <b>slk</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

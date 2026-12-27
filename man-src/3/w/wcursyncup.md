---
title: "wcursyncup(3)"
name: "wcursyncup"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcursyncup/"
description: "newwin, delwin, mvwin, subwin, derwin, mvderwin, dupwin, wsyncup, syncok, wcursyncup, wsyncdown – create and manipulate curses windows"
---

<p><b>newwin</b>, <b>delwin</b>, <b>mvwin</b>, <b>subwin</b>, <b>derwin</b>, <b>mvderwin</b>, <b>dupwin</b>, <b>wsyncup</b>, <b>syncok</b>, <b>wcursyncup</b>, <b>wsyncdown</b> - create and manipulate <i>curses</i> windows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
WINDOW * newwin(
	int nlines, int ncols,
	int begin_y, int begin_x);
int delwin(WINDOW * win);
int mvwin(WINDOW * win, int y, int x);
WINDOW * subwin(WINDOW * orig,
	int nlines, int ncols,
	int begin_y, int begin_x);
WINDOW * derwin(WINDOW * orig,
	int nlines, int ncols,
	int begin_y, int begin_x);
int mvderwin(WINDOW * win, int par_y, int par_x);
WINDOW * dupwin(WINDOW * win);
void wsyncup(WINDOW * win);
int syncok(WINDOW * win, bool bf);
void wcursyncup(WINDOW * win);
void wsyncdown(WINDOW * win);</code></pre><h2>DESCRIPTION</h2> <h3>newwin</h3>
<p>Calling <b>newwin</b> creates and returns a pointer to a new window with the given number of lines and columns. The upper left-hand corner of the window is at</p>
<p>line <i>begin</i>_<i>y</i>,
<br/>
column <i>begin</i>_<i>x</i></p>
<p>If either <i>nlines</i> or <i>ncols</i> is zero, they default to</p>
<p><b>LINES -</b> <i>begin</i>_<i>y</i> and
<br/>
<b>COLS -</b> <i>begin</i>_<i>x</i>.</p>
<p>A new full-screen window is created by calling <b>newwin(0,0,0,0)</b>.</p>
<p>Regardless of the function used for creating a new window (e.g., <b>newwin</b>, <b>subwin</b>, <b>derwin</b>, <b>newpad</b>), rather than a duplicate (with <b>dupwin</b>), all of the window modes are initialized to the default values. The following functions set a window's modes after it is created:</p> <p><b>idcok</b>, <b>idlok</b>, <b>immedok</b>, <b>keypad</b>, <b>leaveok</b>, <b>nodelay</b>, <b>notimeout</b>, <b>scrollok</b>, <b>setscrreg</b>, <b>syncok</b>, <b>wbkgdset</b>, <b>wbkgrndset</b>, and <b>wtimeout</b>.</p> <h3>delwin</h3>
<p>Calling <b>delwin</b> deletes the named window, freeing all memory associated with it (it does not actually erase the window's screen image). Subwindows must be deleted before the main window can be deleted.</p> <h3>mvwin</h3>
<p>Calling <b>mvwin</b> moves the window so that the upper left-hand corner is at position (<i>x</i>, <i>y</i>). If the move would cause the window to be off the screen, it is an error and the window is not moved. Moving subwindows is allowed, but should be avoided.</p> <h3>subwin</h3>
<p>Calling <b>subwin</b> creates and returns a pointer to a new window with the given number of lines, <i>nlines</i>, and columns, <i>ncols</i>. The window is at position (<i>begin</i>_<i>y</i>, <i>begin</i>_<i>x</i>) on the screen. The subwindow shares memory with the window <i>orig</i>, its <i>ancestor</i>, so that changes made to one window will affect both windows. When using this routine, it is necessary to call <b>touchwin</b> or <b>touchline</b> on <i>orig</i> before calling <b>wrefresh</b> on the subwindow.</p> <h3>derwin</h3>
<p>Calling <b>derwin</b> is the same as calling <b>subwin,</b> except that <i>begin</i>_<i>y</i> and <i>begin</i>_<i>x</i> are relative to the origin of the window <i>orig</i> rather than the screen. There is no difference between the subwindows and the derived windows.</p> <h3>mvderwin</h3>
<p>Calling <b>mvderwin</b> moves a derived window (or subwindow) inside its parent window. The screen-relative parameters of the window are not changed. This routine is used to display different parts of the parent window at the same physical position on the screen.</p> <h3>dupwin</h3>
<p>Calling <b>dupwin</b> creates an exact duplicate of the window <i>win</i>.</p> <h3>wsyncup</h3>
<p>Calling <b>wsyncup</b> touches all locations in ancestors of <i>win</i> that are changed in <i>win</i>. If <b>syncok</b> is called with second argument <b>TRUE</b> then <b>wsyncup</b> is called automatically whenever there is a change in the window.</p> <h3>wsyncdown</h3>
<p>The <b>wsyncdown</b> routine touches each location in <i>win</i> that has been touched in any of its ancestor windows. This routine is called by <b>wrefresh</b>, so it should almost never be necessary to call it manually.</p> <h3>wcursyncup</h3>
<p>The routine <b>wcursyncup</b> updates the current cursor position of all the ancestors of the window to reflect the current cursor position of the window.</p> <h2>RETURN VALUE</h2>
<p>Functions that return integers return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>Functions that return pointers return a null pointer on failure.</p>
<p><i>ncurses</i> defines several error conditions.</p>
<dl> 
<dt>•</dt> 
<dd><b>delwin</b> returns <b>ERR</b> if <i>win</i> is a null pointer, or if it is the parent of another window.</dd>
<dd><i>ncurses</i> maintains a list of windows, and checks that the pointer passed to <b>delwin</b> is one that it created, returning <b>ERR</b> if it was not.</dd></dl>
<ul> <li><b>derwin</b> returns <b>ERR</b> if <i>orig</i> is a null pointer, or if any of the ordinate or dimension arguments is negative, or if the resulting window does not fit inside the parent window.</li> <li><b>dupwin</b> returns <b>ERR</b> if <i>win</i> is a null pointer.</li> <li><b>mvderwin</b> returns <b>ERR</b> if <i>win</i> is a null pointer, or if any part of the window would be placed off-screen.</li> <li><b>mvwin</b> returns <b>ERR</b> if <i>win</i> is a null pointer, if <i>win</i> is a pad, or if any part of the window would be placed off-screen.</li> <li><b>newwin</b> returns <b>ERR</b> if any of its arguments is negative.</li> <li><b>subwin</b> returns <b>ERR</b> if <i>orig</i> is a null pointer, or if any of the ordinate or dimension arguments is negative, or if the resulting window does not fit inside the parent window.</li> <li><b>syncok</b> returns <b>ERR</b> if <i>win</i> is a null pointer.</li>
</ul>
<p>Functions that return a window pointer fail if memory allocation for their data structures fails.</p>
<p>All of these functions fail if the screen has not been initialized; see <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES).</p> <h2>NOTES</h2>
<p><b>syncok</b> may be implemented as a macro.</p>
<p>Calling <b>syncup</b> on a window and making many small changes to it could degrade performance.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for <i>delwin</i>, <i>derwin</i>, <i>dupwin</i>, <i>newwin</i>, <i>mvderwin</i>, or <i>syncok</i>.</p>
<p>For functions returning integers (except <i>delwin</i>), SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>Regarding <i>delwin</i>, X/Open Curses states that</p> <p>[t]he application must delete subwindows before deleting the main window.</p> <p>If <i>delwin</i> is asked to delete a parent window, it can succeed only if the <i>curses</i> library keeps a list of its subwindows. SVr4 <i>curses</i> kept a count of the number of subwindows rather than a list. It simply returned <b>ERR</b> when asked to delete a subwindow. Solaris X/Open <i>curses</i> (<i>xcurses</i>) does not make even that check, and will delete a parent window that still has subwindows. <i>PDCurses</i> also behaves this way.</p>
<p><i>ncurses</i> 4.0 (1996) and later maintains a list of windows for each screen to ensure that a window has no subwindows before allowing its deletion. NetBSD <i>curses</i> has followed suit since 2003.</p>
<p>SVr4 <i>curses</i> documentation is unclear about what <i>wsyncup</i> and <i>wsyncdown</i> actually do. It seems to imply that they are supposed to touch only those lines that are affected by changes to a window's ancestors. The description and behavior of these functions in <i>ncurses</i> is patterned on the X/Open Curses standard; this approach may result in slower updates.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>touch</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

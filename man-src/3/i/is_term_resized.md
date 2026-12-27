---
title: "is_term_resized(3)"
name: "is_term_resized"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_term_resized/"
description: "is_term_resized, resize_term, resizeterm – manage the terminal dimensions understood by curses"
---

<p><b>is_term_resized</b>, <b>resize_term</b>, <b>resizeterm</b> - manage the terminal dimensions understood by <i>curses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
bool is_term_resized(int lines, int columns);
int resize_term(int lines, int columns);
int resizeterm(int lines, int columns);</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension to the <i>curses</i> library. It provides callers with a hook into the <i>ncurses</i> data to resize windows, primarily for use by programs running in an X Window terminal (e.g., xterm) when the terminal's screen size is changed by the user:</p>
<ul> <li><i>curses</i> windows cannot extend outside the screen. If the terminal is shrunk, <i>curses</i> windows must be shrunk to fit.</li> <li>If the terminal is stretched, rows and/or columns can be added to existing windows. The added cells should match the current attributes of the windows.</li>
</ul>
<p>If the application has not set up a handler for <i>SIGWINCH</i> when it initializes <i>ncurses</i> (by calling <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES)), then <i>ncurses</i> establishes a <i>SIGWINCH</i> handler that notifies the library when a window-resizing event has occurred. The library checks for this notification</p>
<ul> <li>when reading input data,</li> <li>when implicitly resuming program mode (e.g., between <b>endwin</b>(3NCURSES) and <b>wrefresh</b>(3NCURSES)), and</li> <li>when explicitly resuming program mode in <b>restartterm</b>(3NCURSES).</li>
</ul>
<p>When the library has found that the terminal's window-size has changed, it calls <b>resizeterm</b> to update its data structures.</p>
<p>An application which establishes its own <i>SIGWINCH</i> handler can call <b>resizeterm</b>, but in that case, the library will not see <i>SIGWINCH</i>, and proper layout will rely upon the application.</p> <h3>resizeterm</h3>
<p>The function <b>resizeterm</b> resizes the standard and current windows (i.e., <b>stdscr</b> and <b>curscr</b>) to the specified dimensions, and adjusts other bookkeeping data used by the <i>ncurses</i> library that record the window dimensions such as the <b>LINES</b> and <b>COLS</b> variables.</p> <h3>resize_term</h3>
<p>Most of the work for <b>resizeterm</b> is done by the inner function <b>resize_term</b>. The outer function <b>resizeterm</b> adds bookkeeping for the <i>SIGWINCH</i> handler, as well as repainting the soft-key area (see <b>slk_touch</b>(3NCURSES)).</p>
<p>The <b>resize_term</b> function attempts to resize all windows. This helps with simple applications. However:</p>
<ul> <li>It is not possible to automatically resize pads.</li> <li>Applications which have complicated layouts should check for <b>KEY_RESIZE</b> returned from <b>wgetch</b>, and adjust their layout, e.g., using <b>wresize</b> and <b>mvwin</b>, or by recreating the windows.</li>
</ul>
<p>When resizing windows, <b>resize_term</b> recursively adjusts subwindows, keeping them within the updated parent window's limits. If a top-level window happens to extend to the screen's limits, then on resizing the window, <b>resize_term</b> will keep the window extending to the corresponding limit, regardless of whether the screen has shrunk or grown.</p> <h3>is_term_resized</h3>
<p>A support function <b>is_term_resized</b> is provided so that applications can check if the <b>resize_term</b> function would modify the window structures. It returns <b>TRUE</b> if the windows would be modified, and <b>FALSE</b> otherwise.</p> <h2>RETURN VALUE</h2>
<p>Except as noted, these functions return the integer <b>ERR</b> upon failure and <b>OK</b> on success. They will fail if either of the dimensions are less than or equal to zero, or if an error occurs while (re)allocating memory for the windows.</p> <h2>NOTES</h2>
<p>While these functions are intended to be used to support a signal handler (i.e., for <i>SIGWINCH</i>), care should be taken to avoid invoking them in a context where <b>malloc</b> or <b>realloc</b> may have been interrupted, since it uses those functions.</p>
<p>If <i>ncurses</i> is configured to supply its own <i>SIGWINCH</i> handler,</p>
<ul> <li>on receipt of a <i>SIGWINCH</i>, the handler sets a flag</li> <li>which is tested in <b>wgetch</b>(3NCURSES), <b>doupdate</b>(3NCURSES) and <b>restartterm</b>(3NCURSES),</li> <li>in turn, calling the <b>resizeterm</b> function,</li> <li>which <b>ungetch</b>'s a <b>KEY_RESIZE</b> which will be read on the next call to <b>wgetch</b>.</li>
</ul>
<dl> 
 
<dd>The <b>KEY_RESIZE</b> alerts an application that the screen size has changed, and that it should repaint special features such as pads that cannot be done automatically.</dd> 
 
<dd>Calling <b>resizeterm</b> or <b>resize_term</b> directly from a signal handler is unsafe. This indirect method is used to provide a safe way to resize the <i>ncurses</i> data structures.</dd>
</dl>
<p>If the environment variables <i>LINES</i> or <i>COLUMNS</i> are set, this overrides the library's use of the window size obtained from the operating system. Thus, even if a <i>SIGWINCH</i> is received, no screen size change may be recorded.</p> <h2>PORTABILITY</h2>
<p>It is possible to resize the screen with SVr4 <i>curses</i>, by</p>
<ul> <li>exiting <i>curses</i> with <b>endwin</b>(3NCURSES) and</li> <li>resuming using <b>refresh</b>(3NCURSES).</li>
</ul>
<p>Doing that clears the screen and is visually distracting.</p>
<p><i>ncurses</i> introduced this extension in mid-1995. NetBSD <i>curses</i> adopted it in 2001 and <i>PDCurses</i> in 2003.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey (from an equivalent function written in 1988 for BSD <i>curses</i>)</p> <h2>SEE ALSO</h2>
<p><b>getch</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>wresize</b>(3NCURSES)</p>

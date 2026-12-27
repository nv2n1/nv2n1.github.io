---
title: "delscreen(3)"
name: "delscreen"
section: "3"
letter: "d"
url: "/docs/linux/man/3-delscreen/"
description: "initscr, newterm, endwin, isendwin, set_term, delscreen – initialize, manipulate, or tear down curses terminal interface"
---

<p><b>initscr</b>, <b>newterm</b>, <b>endwin</b>, <b>isendwin</b>, <b>set_term</b>, <b>delscreen</b> - initialize, manipulate, or tear down <i>curses</i> terminal interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
WINDOW * initscr(void);
int endwin(void);
bool isendwin(void);
SCREEN * newterm(const char * type, FILE * outf, FILE * inf);
SCREEN * set_term(SCREEN * new);
void delscreen(SCREEN * sp);</code></pre><h2>DESCRIPTION</h2> <h3>initscr</h3>
<p><b>initscr</b> determines the terminal type and initializes the library's <i>SCREEN</i>, <i>WINDOW</i>, and other data structures. It is normally the first <i>curses</i> function call a program performs. However, an application with unusual needs might employ a few other <i>curses</i> functions beforehand:</p>
<ul> <li><b>slk_init</b>(3NCURSES) to set up soft-label keys;</li> <li><b>filter</b>(3NCURSES) if the program is designed to operate in a process pipeline;</li> <li><b>ripoffline</b>(3NCURSES) to reserve up to five lines at the top and/or bottom of the screen from management by <b>stdscr</b>, the standard <i>curses</i> window; and</li> <li><b>use_env</b>(3NCURSES) and/or <b>use_tioctl</b>(3NCURSES) to configure use of the process environment and operating system's terminal driver, respectively, when determining the dimensions of the terminal display.</li>
</ul>
<p>Further, a <i>curses</i> program might call <b>newterm</b> prior to or instead of <b>initscr</b> in two specialized cases described in its subsection below.</p>
<p><b>initscr</b> causes the first <b>refresh</b>(3NCURSES) call to clear the screen. If errors occur, <b>initscr</b> writes an appropriate diagnostic message to the standard error stream and exits; otherwise, it returns a pointer to <b>stdscr</b>.</p> <h3>newterm</h3>
<p>An application that manages multiple terminals should call <b>newterm</b> once for each such device <i>instead</i> of <b>initscr</b>. <b>newterm</b>'s arguments are</p>
<ul> <li>the <i>type</i> of the associated terminal, or a null pointer to use the <i>TERM</i> environment variable;</li> <li>an output stream <i>outf</i> connected to the terminal; and</li> <li>an input stream <i>inf</i> connected to the terminal.</li>
</ul>
<p><b>newterm</b> returns a variable of pointer-to-<i>SCREEN</i> type, which should be saved for later use with <b>set_term</b> and <b>delscreen</b>.</p>
<p><b>newterm</b> passes the file descriptor of the output stream to the <i>terminfo</i> function <b>setupterm</b>(3NCURSES), which returns a pointer to a <i>TERMINAL</i> structure that <b>newterm</b> stores in the <i>SCREEN</i> it returns to the application.</p>
<p>An application that needs to inspect a terminal type's capabilities, so that it can continue to run in a line-oriented mode if the terminal type does not support capabilities the application demands, would also use <b>newterm</b>. If at most one terminal connection is needed, the programmer could perform such a capability test, decide the mode in which to operate, then call <b>delscreen</b> on the pointer returned by <b>newterm</b>, and proceed with either <b>initscr</b> or a non-<i>curses</i> interface.</p> <h3>endwin</h3>
<p>The program must also call <b>endwin</b> for each terminal being used before exiting from <i>curses</i>. If <b>newterm</b> is called more than once for the same terminal, the first terminal referred to must be the last one for which <b>endwin</b> is called.</p>
<p>A program should always call <b>endwin</b> before exiting the application or temporarily suspending <i>curses</i>'s management of the terminal. <b>endwin</b>:</p>
<ul> <li>(if <b>start_color</b>(3NCURSES) has been called) resets the terminal's foreground and background colors to correspond with those of color pair 0 (the default pair),</li> <li>moves the cursor to the lower left-hand corner of the screen,</li> <li>(if <b>start_color</b>(3NCURSES) has been called) restores the default color pair,</li> <li>clears the line,</li> <li>sets the cursor to normal visibility (see <b>curs_set</b>(3NCURSES)),</li> <li>if applicable, stops cursor-addressing mode using the <b>exit_ca_mode</b> (<b>rmcup</b>) terminal capability, and</li> <li>restores terminal modes (see <b>reset_shell_mode</b>(3NCURSES)).</li>
</ul>
<p>Calling <b>refresh</b>(3NCURSES) or <b>doupdate</b>(3NCURSES) after a temporary suspension causes <i>curses</i> to resume managing the terminal.</p> <h3>isendwin</h3>
<p><b>isendwin</b> returns <b>TRUE</b> if <b>wrefresh</b>(3NCURSES) has not been called since the most recent <b>endwin</b> call, and <b>FALSE</b> otherwise.</p> <h3>set_term</h3>
<p><b>set_term</b> re-orients the <i>curses</i> library's operations to another terminal when the application has arranged to manage more than one with <b>newterm</b>. <b>set_term</b> expects a <i>SCREEN</i> pointer previously returned by <b>newterm</b> as an argument, and returns the previous one. <b>set_term</b> is the only standard <i>curses</i> API function that manipulates <i>SCREEN</i> pointers; all others affect only the current terminal (but see <b>sp_funcs</b>(3NCURSES)).</p> <h3>delscreen</h3>
<p><b>delscreen</b> frees the storage backing the supplied <i>SCREEN</i> pointer argument. <b>endwin</b> does not, so that an application can resume managing a terminal with <i>curses</i> after a (possibly conditional or temporary) suspension; see <b>kernel</b>(3NCURSES). Use <b>delscreen</b> after <b>endwin</b> when the application has no more need of a terminal device but will not soon exit.</p> <h2>RETURN VALUE</h2>
<p><b>delscreen</b> returns no value. <b>endwin</b> returns <b>OK</b> on success and <b>ERR</b> on failure. <b>isendwin</b> returns <b>TRUE</b> or <b>FALSE</b> as described above.</p>
<p>In <i>ncurses</i>,</p>
<dl> 
<dt>•</dt> 
<dd><b>endwin</b> returns <b>ERR</b> if</dd>
</dl> <ul> <li>the terminal was not initialized,</li> <li>it is called more than once without updating the screen, or</li> <li>its call of <b>reset_shell_mode</b>(3NCURSES) returns <b>ERR</b>; and</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>newterm</b> returns <b>ERR</b> if it cannot allocate storage for the <i>SCREEN</i> structure or the <i>WINDOW</i> structures automatically associated with it: <b>curscr</b>, <b>newscr</b>, and <b>stdscr</b>.</dd>
</dl>
<p>Functions that return pointers return null pointers on error. In <i>ncurses</i>, <b>set_term</b> does not fail, and <b>initscr</b> exits the application if it does not operate successfully.</p> <h2>NOTES</h2>
<p><i>ncurses</i> establishes signal handlers when a function that initializes a <i>SCREEN</i>, either <b>initscr</b> or <b>newterm</b>, is first called. Applications that wish to handle the following signals themselves should set up their corresponding handlers <i>after</i> initializing the screen.</p>
<dl> 
<dt><i>SIGINT</i></dt> 
<dd><i>ncurses</i>'s handler <i>attempts</i> to clean up the screen on exit. Although it <i>usually</i> works as expected, there are limitations.</dd>
</dl> <ul> <li>Walking the <i>SCREEN</i> list is unsafe, since all list management is done without any signal blocking.</li> <li>When an application has been built with the <i>_REENTRANT</i> macro defined (and corresponding system support), <b>set_term</b> uses functions that could deadlock or misbehave in other ways.</li> <li><b>endwin</b> calls other functions, many of which use <i><a href="/docs/linux/man/3-stdio/">stdio</a></i>(3) or other library functions that are clearly unsafe.</li>
</ul> <dl> 
<dt><i>SIGTERM</i></dt> 
<dd><i>ncurses</i> uses the same handler as for <i>SIGINT</i>, with the same limitations. It is not mentioned in X/Open Curses, but is more suitable for this purpose than <i>SIGQUIT</i> (which is used in debugging).</dd> 
<dt><i>SIGTSTP</i></dt> 
<dd><i>ncurses</i>'s handler manages the terminal-generated stop signal, used in job control. When resuming the process, <i>ncurses</i> discards pending input with <b>flushinp</b>(3NCURSES) and repaints the screen, assuming that it has been completely altered. It also updates the saved terminal modes with <b>def_shell_mode</b>(3NCURSES).</dd> 
<dt><i>SIGWINCH</i></dt> 
<dd><i>ncurses</i> handles changes to the terminal's window size, a phenomenon ignored in standardization efforts. It sets a (signal-safe) variable that is later tested by <b>wgetch</b>(3NCURSES) and <b>wget_wch</b>(3NCURSES).</dd>
</dl> <ul> <li><b>wgetch</b> returns the key code <b>KEY_RESIZE</b>.</li> <li><b>wget_wch</b> returns <b>KEY_CODE_YES</b> and sets its <i>wch</i> parameter to <b>KEY_RESIZE</b>.</li>
</ul> <dl> 
 
<dd>At the same time, <i>ncurses</i> calls <b>resizeterm</b>(3NCURSES) to adjust the standard screen <b>stdscr</b> and update global variables such as <b>LINES</b> and <b>COLS</b>.</dd>
</dl> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h3>Differences</h3>
<p>X/Open Curses specifies that portable applications must not call <i>initscr</i> more than once.</p>
<ul> <li>The portable way to use <i>initscr</i> is once only, using <i>refresh</i> to restore the screen after <i>endwin</i>.</li> <li><i>ncurses</i> permits use of <i>initscr</i> after <i>endwin</i>.</li>
</ul>
<p><i>initscr</i> in BSD, from its inception (1980) through the Net/2 release (1991) returned <i>ERR</i> cast to a <i>WINDOW</i> pointer when detecting an error. 4.4BSD (1995) instead returned a null pointer. Neither exited the application. It is safe but redundant to check the return value of <i>initscr</i> in X/Open Curses.</p>
<p>Calling <i>endwin</i> does not dispose of the memory allocated by <i>initscr</i> or <i>newterm</i>. Deleting a <i>SCREEN</i> provides a way to do this.</p>
<ul> <li>X/Open Curses does not say what happens to <i>WINDOW</i>s when <i>delscreen</i> “frees storage associated with the <i>SCREEN</i>” nor does the SVr4 documentation help, adding that it should be called after <i>endwin</i> if a <i>SCREEN</i> is no longer needed.</li> <li>However, every <i>WINDOW</i> is implicitly associated with a <i>SCREEN</i>, so it is reasonable to expect <i>delscreen</i> to dispose of them.</li> <li>SVr4 deletes the standard <i>WINDOW</i> structures <i>stdscr</i> and <i>curscr</i> as well as a work area <i>newscr</i>. It ignores other windows.</li> <li>Since version 4.0 (1996), <i>ncurses</i> has maintained a list of all windows for each screen, using that information to delete those windows when <i>delscreen</i> is called.</li> <li>NetBSD copied this feature of <i>ncurses</i> in 2001. <i>PDCurses</i> follows the SVr4 model, deleting only the standard <i>WINDOW</i> structures and <i>newscr</i>.</li>
</ul> <h3>High-level versus Low-level Functions</h3>
<p>Implementations disagree regarding the level of abstraction applicable to a function or property. For example, <i>SCREEN</i> (returned by <i>newterm</i>) and <i>TERMINAL</i> (returned by <b>setupterm</b>(3NCURSES)) hold file descriptors for the output stream. If an application switches screens using <i>set_term</i>, or switches terminals using <b>set_curterm</b>(3NCURSES), applications using the output file descriptor can behave differently depending on the structure holding the corresponding descriptor.</p>
<ul> <li>NetBSD's <i>baudrate</i> function uses the descriptor in <i>TERMINAL</i>. <i>ncurses</i> and SVr4 use the descriptor in <i>SCREEN</i>.</li> <li>NetBSD and <i>ncurses</i> use the descriptor in <i>TERMINAL</i> for terminal I/O modes, e.g., <b>def_shell_mode</b>(3NCURSES), <b>def_prog_mode</b>(3NCURSES). SVr4 uses the descriptor in <i>SCREEN</i>.</li>
</ul> <h3>Unset <i>TERM</i> Environment Variable</h3>
<p>If the <i>TERM</i> variable is not set in the environment or has an empty value, <i>initscr</i> uses the value “unknown”, which normally corresponds to a terminal entry with the <b>generic</b> (<b>gn</b>) capability. Generic entries are detected by <b>setupterm</b>(3NCURSES) and cannot be used for full-screen operation. Other implementations may handle a missing or empty <i>TERM</i> variable differently.</p> <h3>Signal Handlers</h3>
<p>Quoting X/Open Curses Issue 7, section 3.1.1:</p> <p>Curses implementations may provide for special handling of the SIGINT, SIGQUIT, and SIGTSTP signals if their disposition is SIG_DFL at the time <i>initscr</i>() is called...</p>
<p>Any special handling for these signals may remain in effect for the life of the process or until the process changes the disposition of the signal.</p>
<p>None of the Curses functions are required to be safe with respect to signals...</p> <p>Section “NOTES” above discusses <i>ncurses</i>'s signal handlers.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>initscr</i> and <i>endwin</i>.</p>
<p>SVr2 (1984) added <i>newterm</i> and <i>set_term</i>.</p>
<p>SVr3.1 (1987) supplied <i>delscreen</i> and <i>isendwin</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>kernel</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>slk</b>(3NCURSES), <b>terminfo</b>(3NCURSES), <b>util</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

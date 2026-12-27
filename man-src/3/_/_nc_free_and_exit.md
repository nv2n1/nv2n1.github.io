---
title: "_nc_free_and_exit(3)"
name: "_nc_free_and_exit"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_nc_free_and_exit/"
description: "exit_curses, exit_terminfo – check for memory leaks in curses"
---

<p><b>exit_curses</b>, <b>exit_terminfo</b> - check for memory leaks in <i>curses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
void exit_curses(int code);
#include &lt;term.h&gt;
void exit_terminfo(int code);
/* deprecated (intentionally not declared in curses.h or term.h) */
void _nc_freeall(void);
void _nc_free_and_exit(int code);
void _nc_free_tinfo(int code);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to simplify analysis of memory leaks in the <i>ncurses</i> library.</p>
<p>Any implementation of curses must not free the memory associated with a screen, since (even after calling <b>endwin</b>(3NCURSES)), it must be available for use in the next call to <b>refresh</b>(3NCURSES). There are also chunks of memory held for performance reasons. That makes it hard to analyze curses applications for memory leaks. When using the specially configured debugging version of the <i>ncurses</i> library, applications can call functions which free those chunks of memory, simplifying the process of memory-leak checking.</p>
<p>Some of the functions are named with a “_nc_” prefix because they are not intended for use in the non-debugging library:</p>
<dl> 
<dt><b>_nc_freeall</b></dt> 
<dd>This frees (almost) all of the memory allocated by <i>ncurses</i>.</dd> 
<dt><b>_nc_free_and_exit</b></dt> 
<dd>This frees the memory allocated by <i>ncurses</i> (like <b>_nc_freeall</b>), and exits the program. It is preferred over <b>_nc_freeall</b> since some of that memory may be required to keep the application running. Simply exiting (with the given exit-code) is safer.</dd> 
<dt><b>_nc_free_tinfo</b></dt> 
<dd>Use this function if only the low-level terminfo functions (and corresponding library) are used. Like <b>_nc_free_and_exit</b>, it exits the program after freeing memory.</dd>
</dl>
<p>The functions prefixed “_nc” are normally not available; they must be configured into the library at build time using the <b>--disable-leaks</b> option. That compiles-in code that frees memory that normally would not be freed.</p>
<p>The <b>exit_curses</b> and <b>exit_terminfo</b> functions call <b>_nc_free_and_exit</b> and <b>_nc_free_tinfo</b> if the library is configured to support memory-leak checking. If the library is not configured to support memory-leak checking, they simply call <b>exit</b>.</p> <h2>RETURN VALUE</h2>
<p>These functions do not return a value.</p> <h2>PORTABILITY</h2>
<p>These functions are not part of X/Open Curses; nor do other implementations of curses provide a similar feature.</p>
<p>In any implementation of X/Open Curses, an application can free part of the memory allocated by curses:</p>
<dl> 
<dt>•</dt> 
<dd>The portable part of <b>exit_curses</b> can be freed using <b>delscreen</b>, passing the <i>SCREEN</i> pointer returned by <b>newterm</b>.</dd>
<dd>In some implementations, there is a global variable <b>sp</b> which could be used, e.g., if the screen were only initialized using <b>initscr</b>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The portable part of <b>exit_terminfo</b> can be freed using <b>del_curterm</b>.</dd>
<dd>In this case, there is a global variable <b>cur_term</b> which can be used as parameter.</dd></dl> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>terminfo</b>(3NCURSES)</p>

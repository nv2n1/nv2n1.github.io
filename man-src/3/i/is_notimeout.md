---
title: "is_notimeout(3)"
name: "is_notimeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_notimeout/"
description: "is_cleared, is_idlok, is_idcok, is_immedok, is_keypad, is_leaveok, is_nodelay, is_notimeout, is_pad, is_scrollok, is_subwin, is_syncok, wgetdelay, wgetparent, wgetscrreg – obtain curses window properties"
---

<p><b>is_cleared</b>, <b>is_idlok</b>, <b>is_idcok</b>, <b>is_immedok</b>, <b>is_keypad</b>, <b>is_leaveok</b>, <b>is_nodelay</b>, <b>is_notimeout</b>, <b>is_pad</b>, <b>is_scrollok</b>, <b>is_subwin</b>, <b>is_syncok</b>, <b>wgetdelay</b>, <b>wgetparent</b>, <b>wgetscrreg</b> - obtain <i>curses</i> window properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
bool is_cleared(const WINDOW *win);
bool is_idcok(const WINDOW *win);
bool is_idlok(const WINDOW *win);
bool is_immedok(const WINDOW *win);
bool is_keypad(const WINDOW *win);
bool is_leaveok(const WINDOW *win);
bool is_nodelay(const WINDOW *win);
bool is_notimeout(const WINDOW *win);
bool is_pad(const WINDOW *win);
bool is_scrollok(const WINDOW *win);
bool is_subwin(const WINDOW *win);
bool is_syncok(const WINDOW *win);
WINDOW * wgetparent(const WINDOW *win);
int wgetdelay(const WINDOW *win);
int wgetscrreg(const WINDOW *win, int *top, int *bottom);</code></pre><h2>DESCRIPTION</h2>
<p><i>ncurses</i> provides functions returning properties of a <i>WINDOW</i> structure, allowing it to be “opaque” if the application defines the <b>NCURSES_OPAQUE</b> preprocessor symbol. <i>Opacity</i> in this sense means that the members of <i>struct</i> data types are not directly accessible (for instance, through “.” or “-&gt;” operators), but instead must be queried and/or set via library functions. Advantages of opacity include greater abstraction and improved management of concurrent accesses to data structures, keeping object states coherent.</p>
<dl> 
<dt><b>is_cleared</b></dt> 
<dd>returns the value set by <b>clearok</b>(3NCURSES).</dd> 
<dt><b>is_idcok</b></dt> 
<dd>returns the value set by <b>idcok</b>(3NCURSES).</dd> 
<dt><b>is_idlok</b></dt> 
<dd>returns the value set by <b>idlok</b>(3NCURSES).</dd> 
<dt><b>is_immedok</b></dt> 
<dd>returns the value set by <b>immedok</b>(3NCURSES).</dd> 
<dt><b>is_keypad</b></dt> 
<dd>returns the value set by <b>keypad</b>(3NCURSES).</dd> 
<dt><b>is_leaveok</b></dt> 
<dd>returns the value set by <b>leaveok</b>(3NCURSES).</dd> 
<dt><b>is_nodelay</b></dt> 
<dd>returns the value set by <b>nodelay</b>(3NCURSES).</dd> 
<dt><b>is_notimeout</b></dt> 
<dd>returns the value set by <b>notimeout</b>(3NCURSES).</dd> 
<dt><b>is_pad</b></dt> 
<dd>returns <b>TRUE</b> if the window is a pad; that is, it was created by <b>newpad</b>(3NCURSES).</dd> 
<dt><b>is_scrollok</b></dt> 
<dd>returns the value set by <b>scrollok</b>(3NCURSES).</dd> 
<dt><b>is_subwin</b></dt> 
<dd>returns <b>TRUE</b> if the window is a subwindow, that is, it was created by <b>subwin</b>(3NCURSES) or <b>derwin</b>(3NCURSES).</dd> 
<dt><b>is_syncok</b></dt> 
<dd>returns the value set by <b>syncok</b>(3NCURSES).</dd> 
<dt><b>wgetdelay</b></dt> 
<dd>returns the delay timeout set by <b>wtimeout</b>(3NCURSES).</dd> 
<dt><b>wgetparent</b></dt> 
<dd>returns the parent <i>WINDOW</i> pointer for subwindows, or <i>NULL</i> for windows having no parent.</dd> 
<dt><b>wgetscrreg</b></dt> 
<dd>stores the top and bottom rows for the scrolling margin set by <b>wsetscrreg</b>(3NCURSES) in the corresponding arguments, returning <b>ERR</b> upon failure and <b>OK</b> upon successful completion.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These functions return <b>TRUE</b> or <b>FALSE</b> except as noted.</p> <h2>NOTES</h2>
<p><i>ncurses</i> provides both a C function and a preprocessor macro for each function documented in this page.</p> <h2>EXTENSIONS</h2>
<p>These functions originated with <i>ncurses</i>.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>NetBSD <i>curses</i> since 10.1 (2024) supports <i>wgetscr_reg</i>. It also implements <i>getscr_reg</i>, operating on <i>stdscr</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>threads</b>(3NCURSES), <b>window</b>(3NCURSES)</p>

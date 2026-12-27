---
title: "getattrs(3)"
name: "getattrs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getattrs/"
description: "getattrs, getbegx, getbegy, getcurx, getcury, getmaxx, getmaxy, getparx, getpary – get curses cursor and window coordinates or attributes (legacy)"
---

<p><b>getattrs</b>, <b>getbegx</b>, <b>getbegy</b>, <b>getcurx</b>, <b>getcury</b>, <b>getmaxx</b>, <b>getmaxy</b>, <b>getparx</b>, <b>getpary</b> - get <i>curses</i> cursor and window coordinates or attributes (legacy)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int getattrs(const WINDOW *win);
int getbegx(const WINDOW *win);
int getbegy(const WINDOW *win);
int getcurx(const WINDOW *win);
int getcury(const WINDOW *win);
int getmaxx(const WINDOW *win);
int getmaxy(const WINDOW *win);
int getparx(const WINDOW *win);
int getpary(const WINDOW *win);</code></pre><h2>DESCRIPTION</h2>
<p>These legacy functions are simpler to use than the X/Open <i>curses</i> functions:</p>
<dl> 
<dt>•</dt> 
<dd>The <b>getattrs</b> function returns the same attribute data as <b>wattr_get</b>.</dd>
<dd>However, <b>getattrs</b> returns an integer (actually a <b>chtype</b>), while <b>wattr_get</b> returns the current color pair in a separate parameter. In the wide-character library configuration, color pairs may not fit into a <b>chtype</b>, so <b>wattr_get</b> is the only way to obtain the color information.</dd> 
 
<dd>Because <b>getattrs</b> returns the attributes in a single parameter, it would not be possible for an application to distinguish that from <b>ERR</b> (a <i>-1</i>). If the window parameter is null, <b>getattrs</b> returns <b>A_NORMAL</b> (zero).</dd></dl>
<ul> <li>The <b>getbegy</b> and <b>getbegx</b> functions return the same data as <b>getbegyx</b>.</li> <li>The <b>getcury</b> and <b>getcurx</b> functions return the same data as <b>getyx</b>.</li> <li>The <b>getmaxy</b> and <b>getmaxx</b> functions return the same data as <b>getmaxyx</b>.</li> <li>The <b>getpary</b> and <b>getparx</b> functions return the same data as <b>getparyx</b>.</li>
</ul> <h2>RETURN VALUE</h2>
<p>Except as noted, these functions return an integer, or <b>ERR</b> if the window parameter is null.</p> <h2>PORTABILITY</h2>
<p>These functions were supported on Version 7, BSD or System V implementations. None of those implementations checked the window parameter.</p>
<p>The <b>getattrs</b> function and macro are defined to return a (signed) integer for compatibility with those implementations although an unsigned type would have been more appropriate.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>getyx</b>(3NCURSES), <b>opaque</b>(3NCURSES)</p>

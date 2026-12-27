---
title: "mvwhline_set(3)"
name: "mvwhline_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mvwhline_set/"
description: "border_set, wborder_set, box_set, hline_set, whline_set, mvhline_set, mvwhline_set, vline_set, wvline_set, mvvline_set, mvwvline_set – draw borders and lines in a curses window of wide characters"
---

<p><b>border_set</b>, <b>wborder_set</b>, <b>box_set</b>, <b>hline_set</b>, <b>whline_set</b>, <b>mvhline_set</b>, <b>mvwhline_set</b>, <b>vline_set</b>, <b>wvline_set</b>, <b>mvvline_set</b>, <b>mvwvline_set</b> - draw borders and lines in a <i>curses</i> window of wide characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int border_set(const cchar_t *ls, const cchar_t *rs,
      const cchar_t *ts, const cchar_t *bs,
      const cchar_t *tl, const cchar_t *tr,
      const cchar_t *bl, const cchar_t *br);
int wborder_set(WINDOW *win,
      const cchar_t *ls, const cchar_t *rs,
      const cchar_t *ts, const cchar_t *bs,
      const cchar_t *tl, const cchar_t *tr,
      const cchar_t *bl, const cchar_t *br);
int box_set(WINDOW *win, const cchar_t *verch,
      const cchar_t *horch);
int hline_set(const cchar_t *wch, int n);
int whline_set(WINDOW *win, const cchar_t *wch, int n);
int mvhline_set(int y, int x, const cchar_t *wch, int n);
int mvwhline_set(WINDOW *win, int y, int x,
      const cchar_t *wch, int n);
int vline_set(const cchar_t *wch, int n);
int wvline_set(WINDOW *win, const cchar_t *wch, int n);
int mvvline_set(int y, int x, const cchar_t *wch, int n);
int mvwvline_set(WINDOW *win, int y, int x,
      const cchar_t *wch, int n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>border_set</b> and <b>wborder_set</b> functions draw a border around the edges of the current or specified window. These functions do not change the cursor position, and do not wrap.</p>
<p>Other than the window, each argument is a complex character with attributes:</p>
<p><i>ls</i> - left side,
<br/>
<i>rs</i> - right side,
<br/>
<i>ts</i> - top side,
<br/>
<i>bs</i> - bottom side,
<br/>
<i>tl</i> - top left-hand corner,
<br/>
<i>tr</i> - top right-hand corner,
<br/>
<i>bl</i> - bottom left-hand corner, and
<br/>
<i>br</i> - bottom right-hand corner.</p>
<p>If any of these arguments is zero, then the corresponding default values (defined in <b>curses.h</b>) are used instead:</p>
<p><b>WACS_VLINE</b>,
<br/>
<b>WACS_VLINE</b>,
<br/>
<b>WACS_HLINE</b>,
<br/>
<b>WACS_HLINE</b>,
<br/>
<b>WACS_ULCORNER</b>,
<br/>
<b>WACS_URCORNER</b>,
<br/>
<b>WACS_LLCORNER</b>, and
<br/>
<b>WACS_LRCORNER</b>.</p>
<p><b>box_set(</b><i>win</i>, <i>verch</i><b>, </b><i>horch</i><b>);</b> is a shorthand for the following call:</p>
<p><b>wborder_set(</b><i>win</i><b>, </b><i>verch</i><b>, </b><i>verch</i><b>,</b> <br/> <i>horch</i><b>, </b><i>horch</i><b>, NULL, NULL, NULL, NULL);</b></p>
<p>The <b>*line_set</b> functions use <i>wch</i> to draw a line starting at the current cursor position in the window. The line is at most <i>n</i> characters long or as many as fit into the window. The current cursor position is not changed.</p>
<p>The <b>hline_set</b>, <b>mvhline_set</b>, <b>mvwhline_set</b>, and <b>whline_set</b> functions draw a line proceeding toward the last column of the same line.</p>
<p>The <b>vline_set</b>, <b>mvvline_set</b>, <b>mvwvline_set</b>, and <b>wvline_set</b> functions draw a line proceeding toward the last line of the window.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions return <b>OK</b>. Otherwise, they return <b>ERR</b>.</p>
<p>Functions using a window parameter return <b>ERR</b> if it is null.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>border_set</b>, <b>hline_set</b>, <b>mvhline_set</b>, <b>mvvline_set</b>, <b>mvwhline_set</b>, <b>mvwvline_set</b>, and <b>vline_set</b> may be implemented as macros.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>add_wch</b>(3NCURSES), <b>border</b>(3NCURSES), <b>outopts</b>(3NCURSES)</p>

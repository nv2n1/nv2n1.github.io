---
title: "wgetbkgrnd(3)"
name: "wgetbkgrnd"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wgetbkgrnd/"
description: "bkgrnd, wbkgrnd, bkgrndset, wbkgrndset, getbkgrnd, wgetbkgrnd – manipulate background of a curses window of wide characters"
---

<p><b>bkgrnd</b>, <b>wbkgrnd</b>, <b>bkgrndset</b>, <b>wbkgrndset</b>, <b>getbkgrnd</b>, <b>wgetbkgrnd</b> - manipulate background of a <i>curses</i> window of wide characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int bkgrnd(const cchar_t *wch);
int wbkgrnd(WINDOW *win, const cchar_t *wch);
void bkgrndset(const cchar_t *wch);
void wbkgrndset(WINDOW *win, const cchar_t *wch);
int getbkgrnd(cchar_t *wch);
int wgetbkgrnd(WINDOW *win, cchar_t *wch);</code></pre><h2>DESCRIPTION</h2>
<p>Every <i>curses</i> window has a <i>background character</i> property: in the library's wide configuration, it is a <i>curses</i> complex character (<i>cchar_t</i>) that combines a set of attributes (and, if colors are enabled, a color pair identifier) with a character code. When erasing (parts of) a window, <i>curses</i> replaces the erased cells with the background character.</p>
<p><i>curses</i> also uses the background character when writing characters to a populated window.</p>
<ul> <li>The attribute part of the background character combines with all non-blank character cells in the window, as populated by the <b>wadd_wch</b>(3NCURSES) and <b>wins_wch</b>(3NCURSES) families of functions (and those that call them).</li> <li>Both the character code and attributes of the background character combine with blank character cells in the window.</li>
</ul>
<p>The background character's set of attributes becomes a property of the character cell and move with it through any scrolling and insert/delete line/character operations. To the extent possible on the terminal type, <i>curses</i> displays the attributes of the background character as the graphic rendition of a character cell on the display.</p> <h3>bkgrnd, wbkgrnd</h3>
<p><b>bkgrnd</b> and <b>wbkgrnd</b> set the background property of <b>stdscr</b> or the specified window and then apply this setting to every character cell in that window.</p>
<ul> <li>The rendition of every character in the window changes to the new background rendition.</li> <li>Wherever the former background character appears, it changes to the new background character.</li>
</ul>
<p><i>ncurses</i> updates the rendition of each character cell by comparing the character, non-color attributes, and color pair selection. The library applies to following procedure to each cell in the window, whether or not it is blank.</p>
<ul> <li><i>ncurses</i> first compares the cell's character to the previously specified background character; if they match, <i>ncurses</i> writes the new background character to the cell.</li> <li><i>ncurses</i> then checks whether the cell uses color; that is, its color pair value is nonzero. If not, it simply replaces the attributes and color pair in the cell with those from the new background character.</li> <li>If the cell uses color, and its background color matches that of the current window background, <i>ncurses</i> removes attributes that may have come from the current background and adds those from the new background. It finishes by setting the cell's background to use the new window background color.</li> <li>If the cell uses color, and its background color does not match that of the current window background, <i>ncurses</i> updates only the non-color attributes, first removing those that may have come from the current background, and then adding attributes from the new background.</li>
</ul>
<p>If the new background's character is non-spacing, <i>ncurses</i> reuses the old background character, except for one special case: <i>ncurses</i> treats a background character code of zero (0) as a space.</p>
<p>If the terminal does not support color, or if color has not been initialized with <b>start_color</b>(3NCURSES), <i>ncurses</i> ignores the new background character's color pair selection.</p> <h3>bkgrndset, wbkgrndset</h3>
<p><b>bkgrndset</b> and <b>wbkgrndset</b> manipulate the background of the applicable window, without updating the character cells as <b>bkgrnd</b> and <b>wbkgrnd</b> do; only future writes reflect the updated background.</p> <h3>getbkgrnd, wgetbkgrnd</h3>
<p><b>getbkgrnd</b> and <b>wgetbkgrnd</b> respectively obtain <b>stdscr</b>'s or the given window's background character, attributes, and color pair, and store it in their <i>wch</i> argument.</p> <h2>RETURN VALUE</h2>
<p><b>bkgrndset</b> and <b>wbkgrndset</b> do not return a value.</p>
<p>Functions returning an <i>int</i> return <b>ERR</b> upon failure and <b>OK</b> upon success. In <i>ncurses</i>, failure occurs if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li><i>win</i> is <i>NULL</i>, or</li> <li><i>wch</i> is <i>NULL</i>.</li>
</ul> <h2>NOTES</h2>
<p><b>bkgrnd</b>, <b>bkgrndset</b>, and <b>getbkgrnd</b> may be implemented as macros.</p>
<p>Unlike their counterparts in the non-wide-character configuration of <i>ncurses</i>, <b>getbkgrnd</b> and <b>wgetbkgrnd</b> store the background character in a modifiable <i>cchar_t</i> parameter, rather than supplying it as the return value.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>X/Open Curses does not provide details of how the rendition is updated. <i>ncurses</i> follows the approach used in SVr4 <i>curses</i>'s non-wide functions for manipulating the window background.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions.</p> <h2>SEE ALSO</h2>
<p><b>bkgd</b>(3NCURSES) describes the corresponding functions in the non-wide-character configuration of <i>ncurses</i>.</p>
<p><b>ncurses</b>(3NCURSES), <b>add_wch</b>(3NCURSES), <b>attr</b>(3NCURSES)</p>

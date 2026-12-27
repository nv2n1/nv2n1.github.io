---
title: "wbkgdset(3)"
name: "wbkgdset"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wbkgdset/"
description: "bkgdset, wbkgdset, bkgd, wbkgd, getbkgd – manipulate background of a curses window of characters"
---

<p><b>bkgdset</b>, <b>wbkgdset</b>, <b>bkgd</b>, <b>wbkgd</b>, <b>getbkgd</b> - manipulate background of a <i>curses</i> window of characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int bkgd(chtype ch);
int wbkgd(WINDOW *win, chtype ch);
void bkgdset(chtype ch);
void wbkgdset(WINDOW *win, chtype ch);
chtype getbkgd(WINDOW *win);</code></pre><h2>DESCRIPTION</h2>
<p>Every <i>curses</i> window has a <i>background character</i> property: in the library's non-wide-character configuration, it is a <i>curses</i> character (<i>chtype</i>) that combines a set of attributes (and, if colors are enabled, a color pair identifier) with a character code. When erasing (parts of) a window, <i>curses</i> replaces the erased cells with the background character.</p>
<p><i>curses</i> also uses the background character when writing characters to a populated window.</p>
<ul> <li>The attribute part of the background character combines with all non-blank character cells in the window, as populated by the <b>waddch</b>(3NCURSES) and <b>winsch</b>(3NCURSES) families of functions (and those that call them).</li> <li>Both the character code and attributes of the background character combine with blank character cells in the window.</li>
</ul>
<p>The background character's set of attributes becomes a property of the character cell and move with it through any scrolling and insert/delete line/character operations. To the extent possible on the terminal type, <i>curses</i> displays the attributes of the background character as the graphic rendition of a character cell on the display.</p> <h3>bkgd, wbkgd</h3>
<p><b>bkgd</b> and <b>wbkgd</b> set the background property of <b>stdscr</b> or the specified window and then apply this setting to every character cell in that window.</p>
<ul> <li>The rendition of every character in the window changes to the new background rendition.</li> <li>Wherever the former background character appears, it changes to the new background character.</li>
</ul>
<p><i>ncurses</i> updates the rendition of each character cell by comparing the character, non-color attributes, and color pair selection. The library applies the following procedure to each cell in the window, whether or not it is blank.</p>
<ul> <li><i>ncurses</i> first compares the cell's character to the previously specified background character; if they match, <i>ncurses</i> writes the new background character to the cell.</li> <li><i>ncurses</i> then checks whether the cell uses color; that is, its color pair value is nonzero. If not, it simply replaces the attributes and color pair in the cell with those from the new background character.</li> <li>If the cell uses color, and its background color matches that of the current window background, <i>ncurses</i> removes attributes that may have come from the current background and adds those from the new background. It finishes by setting the cell's background to use the new window background color.</li> <li>If the cell uses color, and its background color does not match that of the current window background, <i>ncurses</i> updates only the non-color attributes, first removing those that may have come from the current background, and then adding attributes from the new background.</li>
</ul>
<p>If the new background's character is non-spacing (for example, if it is a control character), <i>ncurses</i> retains the existing background character, except for one special case: <i>ncurses</i> treats a background character code of zero (0) as a space.</p>
<p>If the terminal does not support color, or if color has not been initialized with <b>start_color</b>(3NCURSES), <i>ncurses</i> ignores the new background character's color pair selection.</p> <h3>bkgdset, wbkgdset</h3>
<p><b>bkgdset</b> and <b>wbkgdset</b> manipulate the background of the applicable window, without updating the character cells as <b>bkgd</b> and <b>wbkgd</b> do; only future writes reflect the updated background.</p> <h3>getbkgd</h3>
<p><b>getbkgd</b> returns the given window's background character, attributes, and color pair as a <i>chtype</i>.</p> <h2>RETURN VALUE</h2>
<p><b>bkgdset</b> and <b>wbkgdset</b> do not return a value.</p>
<p>Functions returning an <i>int</i> return <b>ERR</b> upon failure and <b>OK</b> upon success. In <i>ncurses</i>, failure occurs if</p>
<ul> <li>the <i>curses</i> screen has not been initialized, or</li> <li><i>win</i> is <i>NULL</i>.</li>
</ul>
<p><b>getbkgd</b>'s return value is as described above.</p> <h2>NOTES</h2>
<p>Unusually, there is no <b>wgetbkgd</b> function; <b>getbkgd</b> behaves as one would expect <b>wgetbkgd</b> to, accepting a <i>WINDOW</i> pointer argument.</p>
<p><b>bkgd</b> and <b>bkgdset</b> may be implemented as macros.</p>
<p>X/Open Curses mentions that the character part of the background must be a single-byte value. <i>ncurses</i>, like SVr4 <i>curses</i>, checks to ensure that it is, and retains the existing background character if the check fails.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It indicates that <i>bkgd</i>, <i>wbkgd</i>, and <i>getbkgd</i> return <i>ERR</i> on failure (in the case of the last, this value is cast to <i>chtype</i>), but specifies no error conditions for them.</p>
<p>SVr4 documentation says that <i>bkgd</i> and <i>wbkgd</i> return <i>OK</i> “or a non-negative integer if <i>immedok()</i> is set”, referring to the return value from <i>wrefresh</i>, which in SVr4 returns a count of characters written to the window if its <i>immedok</i> property is set; in <i>ncurses</i>, it does not.</p>
<p>Neither X/Open Curses nor the SVr4 manual pages detail how the rendition of characters in the window updates when <i>bkgd</i> or <i>wbkgd</i> changes the background character. <i>ncurses</i>, like SVr4 <i>curses</i>, does not (in its non-wide-character configuration) store the background and window attribute contributions to each character cell separately.</p> <h2>HISTORY</h2>
<p>SVr3.1 (1987) introduced these functions.</p> <h2>SEE ALSO</h2>
<p><b>bkgrnd</b>(3NCURSES) describes the corresponding functions in the wide configuration of <i>ncurses</i>.</p>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>attr</b>(3NCURSES)</p>

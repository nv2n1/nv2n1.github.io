---
title: "extended_slk_color(3)"
name: "extended_slk_color"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extended_slk_color/"
description: "slk_init, slk_set, slk_wset, slk_refresh, slk_noutrefresh, slk_label, slk_clear, slk_restore, slk_touch, slk_attron, slk_attrset, slk_attroff, slk_attr_on, slk_attr_set, slk_attr_off, slk_attr, slk_color, extended_slk_color – curses soft label key routines"
---

<p><b>slk_init</b>, <b>slk_set</b>, <b>slk_wset</b>, <b>slk_refresh</b>, <b>slk_noutrefresh</b>, <b>slk_label</b>, <b>slk_clear</b>, <b>slk_restore</b>, <b>slk_touch</b>, <b>slk_attron</b>, <b>slk_attrset</b>, <b>slk_attroff</b>, <b>slk_attr_on</b>, <b>slk_attr_set</b>, <b>slk_attr_off</b>, <b>slk_attr</b>, <b>slk_color</b>, <b>extended_slk_color</b> - <i>curses</i> soft label key routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int slk_init(int fmt);
int slk_set(int labnum, const char *label, int align);
int slk_wset(int labnum, const wchar_t *label, int align);
char *slk_label(int labnum);
int slk_refresh(void);
int slk_noutrefresh(void);
int slk_clear(void);
int slk_restore(void);
int slk_touch(void);
int slk_attron(const chtype attrs);
int slk_attroff(const chtype attrs);
int slk_attrset(const chtype attrs);
int slk_attr_on(attr_t attrs, void *opts);
int slk_attr_off(const attr_t attrs, void *opts);
int slk_attr_set(const attr_t attrs, short pair, void*opts);
/* extension */
attr_t slk_attr(void);
int slk_color(short pair);
/* extension */
int extended_slk_color(int pair);</code></pre><h2>DESCRIPTION</h2>
<p>These functions manipulate the soft function key labels that some hardware terminals support. For those terminals that do not have soft labels, <i>curses</i> takes over the bottom line of <b>stdscr</b>, reducing its vertical size and the value of <b>LINES</b> by one. By default, <i>curses</i> uses eight labels of up to eight characters each.</p>
<p><i>ncurses</i> furthermore supports a mode comprising twelve labels of up to five characters each, following a convention associated with the IBM PC/AT keyboard. <i>ncurses</i> simulates this mode by taking over up to two lines at the bottom of the screen; it does not try to use any hardware support for this mode.</p> <h3>Initialization</h3>
<p><b>slk_init</b> must be called before <b>initscr</b> or <b>newterm</b>. If <b>initscr</b> eventually uses a line from <b>stdscr</b> to emulate the soft labels, then <i>fmt</i> determines how the labels are arranged on the screen.</p>
<dl> 
<dt><b>0</b></dt> 
<dd>indicates a 3-2-3 arrangement of the labels.</dd> 
<dt><b>1</b></dt> 
<dd>indicates a 4-4 arrangement</dd> 
<dt><b>2</b></dt> 
<dd>indicates the PC-like 4-4-4 mode.</dd> 
<dt><b>3</b></dt> 
<dd>is again the PC-like 4-4-4 mode, but in addition an index line is generated, helping the user to associate each label with its numbered function key. <b>LINES</b> and the vertical size of <b>stdscr</b> are further reduced.</dd>
</dl> <h3>Labels</h3>
<p>Populate the labels with normal strings (<b>slk_set</b>) or wide-character strings (<b>slk_wset</b>). Each function takes three parameters.</p>
<dl> 
<dt><i>labnum</i></dt> 
<dd>is the label number, from <b>1</b> to <b>8</b> (12 if <i>fmt</i> in <b>slk_init</b> is <b>2</b> or <b>3</b>);</dd> 
<dt><i>label</i></dt> 
<dd>is be the string to put on the label, up to eight (five if <i>fmt</i> in <b>slk_init</b> is <b>2</b> or <b>3</b>) characters in length. A empty string or a null pointer sets up a blank label.</dd> 
<dt><i>align</i></dt> 
<dd>is <b>0</b>, <b>1</b>, or <b>2</b>, aligning <i>label</i> to the left, center, or right, respectively, within the 8 (5) character cells housing it.</dd>
</dl>
<p><b>slk_label</b> obtains the string assigned to label number <i>labnum</i>, with any leading and trailing blanks stripped.</p> <h3>Screen Updates</h3>
<p><b>slk_refresh</b> and <b>slk_noutrefresh</b> affect the soft key label lines as <b>wrefresh</b> and <b>wnoutrefresh</b> do the <i>curses</i> window.</p>
<p>The <b>slk_clear</b> routine clears the soft labels from the screen.</p>
<p>The <b>slk_restore</b> routine restores the soft labels to the screen after a <b>slk_clear</b> has been performed.</p>
<p>The <b>slk_touch</b> routine forces all the soft labels to be output the next time a <b>slk_noutrefresh</b> is performed.</p> <h3>Video Attributes</h3>
<p>The <b>slk_attron</b>, <b>slk_attrset</b>, <b>slk_attroff</b>, and <b>slk_attr</b> routines correspond to <b>attron</b>, <b>attrset</b>, <b>attroff</b>, and <b>attr_get</b>, respectively. They have an effect only if soft labels are simulated on the bottom line of the screen. The default highlight for soft key labels is <b>A_STANDOUT</b> (as in System V <i>curses</i>, which does not document this fact).</p> <h3>Colors</h3>
<p>The <b>slk_color</b> routine corresponds to <b>color_set</b>. It has an effect only if soft labels are simulated on the bottom line of the screen.</p>
<p>Because <b>slk_color</b> accepts only <i>short</i> (signed 16-bit integer) values, this implementation provides <b>extended_slk_color</b>, which accepts an <i>int</i> value of at least 32 bits.</p> <h2>RETURN VALUE</h2>
<p>Functions that return integers return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>In <i>ncurses</i>,</p> <dl> 
<dt><b>slk_attr</b></dt> 
<dd>returns the attribute used for the soft keys.</dd> 
<dt><b>slk_attroff</b>, <b>slk_attron</b>, <b>slk_clear</b>, <b>slk_noutrefresh</b>, <b>slk_refresh</b>, <b>slk_touch</b></dt> 
<dd>return <b>ERR</b> if the terminal or the softkeys were not initialized.</dd> 
<dt><b>slk_attrset</b></dt> 
<dd>returns <b>ERR</b> if the terminal or the softkeys were not initialized.</dd> 
<dt><b>slk_attr_set</b></dt> 
<dd>returns <b>ERR</b> if the terminal or the softkeys were not initialized, or the color pair is outside the range 0..<b>COLOR_PAIRS</b>-1.</dd> 
<dt><b>slk_color</b></dt> 
<dd>returns <b>ERR</b> if the terminal or the softkeys were not initialized, or the color pair is outside the range 0..<b>COLOR_PAIRS</b>-1.</dd> 
<dt><b>slk_init</b></dt> 
<dd>returns <b>ERR</b> if the format parameter is outside the range 0..3.</dd> 
<dt><b>slk_label</b></dt> 
<dd>returns <i>NULL</i> on error.</dd> 
<dt><b>slk_set</b></dt> 
<dd>returns <b>ERR</b> if the terminal or the softkeys were not initialized, or the <i>labnum</i> parameter is outside the range of label counts, or if the format parameter is outside the range 0..2, or if memory for the labels cannot be allocated.</dd>
</dl> <h2>NOTES</h2>
<p>Most applications would use <b>slk_noutrefresh</b> because a <b>wrefresh</b> is likely to follow soon.</p> <h2>EXTENSIONS</h2>
<p>X/Open Curses documents the <i>opts</i> argument as reserved for future use, saying that it must be a null pointer. The <i>ncurses </i>6 ABI uses it for the functions that accept a color pair parameter to support extended color pairs.</p>
<p>For functions which modify the color, e.g., <b>slk_attr_set</b>, if <i>opts</i> is set it is treated as a pointer to <i>int</i>, and used to set the color pair instead of the <i>short</i> pair parameter.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<dl> 
<dt>•</dt> 
<dd>X/Open added functions like the SVr4 attribute-manipulation functions <b>slk_attron</b>, <b>slk_attroff</b>, and <b>slk_attrset</b>, but which use <i>attr_t</i> parameters (rather than <i>chtype</i>), along with a reserved <i>opts</i> parameter.</dd>
<dd>Two of these new functions (unlike the SVr4 functions) have no provision for color: <b>slk_attr_on</b> and <b>slk_attr_off</b>.</dd> 
 
<dd>The third function (<b>slk_attr_set</b>) has a color pair parameter.</dd></dl>
<ul> <li>It added <i>const</i> qualifiers to parameters (unnecessarily), and</li> <li>It added <b>slk_color</b>.</li>
</ul>
<p>Although <b>slk_start</b> is declared in the <i>curses</i> header file, it was not documented by SVr4 other than its presence in a list of libtermlib.so.1 symbols. Reading the source code (i.e., Illumos):</p>
<dl> 
<dt>•</dt> 
<dd><b>slk_start</b> has two parameters:</dd>
</dl> <ul> <li><i>ng</i> (number of groups) and</li> <li><i>gp</i> (group pointer).</li>
</ul> <ul> <li>Soft-key groups are an array of <i>ng</i> integers.</li> <li>In SVr4, <b>slk_init</b> calls <b>slk_start</b> passing a null for <i>gp</i>. For this case, <b>slk_start</b> uses the number of groups <i>ng</i> (3 for the 3-2-3 layout, 2 for the 4-4 layout) which <b>slk_init</b> provided.</li>
</ul>
<dl> 
 
<dd>If <i>ng</i> is neither 2 or 3, <b>slk_start</b> checks the terminfo <b>fln</b> (label_format) capability, interpreting that as a comma-separated list of numbers, e.g., “3,2,3” for the 3-2-3 layout.</dd> 
 
<dd>Finally, if there is no <b>fln</b> capability, <b>slk_start</b> returns <b>ERR</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If <b>slk_start</b> is given a non-null <i>gp</i>, it copies the <i>ng</i> elements of the group of soft-keys, up to 16.</dd>
<dd>If there are more than 16 elements, <b>slk_start</b> returns <b>ERR</b>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The format codes <b>2</b> and <b>3</b> for <b>slk_init</b> were added by <i>ncurses</i> in 1996. <i>PDCurses</i> 2.4 added this feature in 2001.</dd>
</dl>
<p>The function <b>slk_attr</b> was added by <i>ncurses</i> in 1996.</p>
<p>X/Open Curses does not specify a limit for the number of colors and color pairs which a terminal can support. However, in its use of <i>short</i> for the parameters, it carries over SVr4's implementation detail for the compiled terminfo database, which uses signed 16-bit numbers. This implementation provides extended versions of those functions which use <i>int</i> parameters, allowing applications to use larger color- and pair-numbers.</p> <h2>HISTORY</h2>
<p>SVr3 introduced these functions: <br/> <b>slk_clear</b> <br/> <b>slk_init</b> <br/> <b>slk_label</b> <br/> <b>slk_noutrefresh</b> <br/> <b>slk_refresh</b> <br/> <b>slk_restore</b> <br/> <b>slk_set</b> <br/> <b>slk_touch</b></p>
<p>SVr4 added these functions: <br/> <b>slk_attroff</b> <br/> <b>slk_attron</b> <br/> <b>slk_attrset</b> <br/> <b>slk_start</b></p>
<p>X/Open Curses added these: <br/> <b>slk_attr_off</b> <br/> <b>slk_attr_on</b> <br/> <b>slk_attr_set</b> <br/> <b>slk_color</b> <br/> <b>slk_wset</b></p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>attr</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

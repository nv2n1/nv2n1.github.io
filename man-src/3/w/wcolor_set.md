---
title: "wcolor_set(3)"
name: "wcolor_set"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcolor_set/"
description: "attr_get, wattr_get, attr_set, wattr_set, attr_off, wattr_off, attr_on, wattr_on, attroff, wattroff, attron, wattron, attrset, wattrset, chgat, wchgat, mvchgat, mvwchgat, color_set, wcolor_set, standend, wstandend, standout, wstandout – manipulate attributes of character cells in curses windows"
---

<p><b>attr_get</b>, <b>wattr_get</b>, <b>attr_set</b>, <b>wattr_set</b>, <b>attr_off</b>, <b>wattr_off</b>, <b>attr_on</b>, <b>wattr_on</b>, <b>attroff</b>, <b>wattroff</b>, <b>attron</b>, <b>wattron</b>, <b>attrset</b>, <b>wattrset</b>, <b>chgat</b>, <b>wchgat</b>, <b>mvchgat</b>, <b>mvwchgat</b>, <b>color_set</b>, <b>wcolor_set</b>, <b>standend</b>, <b>wstandend</b>, <b>standout</b>, <b>wstandout</b> - manipulate attributes of character cells in <i>curses</i> windows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int attr_get(attr_t *attrs, short *pair, void *opts);
int wattr_get(WINDOW *win, attr_t *attrs, short *pair, void *opts);
int attr_set(attr_t attrs, short pair, void *opts);
int wattr_set(WINDOW *win, attr_t attrs, short pair, void *opts);
int attr_off(attr_t attrs, void *opts);
int wattr_off(WINDOW *win, attr_t attrs, void *opts);
int attr_on(attr_t attrs, void *opts);
int wattr_on(WINDOW *win, attr_t attrs, void *opts);
int attroff(int attrs);
int wattroff(WINDOW *win, int attrs);
int attron(int attrs);
int wattron(WINDOW *win, int attrs);
int attrset(int attrs);
int wattrset(WINDOW *win, int attrs);
int chgat(int n, attr_t attr, short pair, const void *opts);
int wchgat(WINDOW *win,
      int n, attr_t attr, short pair, const void *opts);
int mvchgat(int y, int x,
      int n, attr_t attr, short pair, const void *opts);
int mvwchgat(WINDOW *win, int y, int x,
      int n, attr_t attr, short pair, const void *opts);
int color_set(short pair, void* opts);
int wcolor_set(WINDOW *win, short pair, void* opts);
int standend(void);
int wstandend(WINDOW *win);
int standout(void);
int wstandout(WINDOW *win);</code></pre><h2>DESCRIPTION</h2>
<p>These routines manipulate the current attributes of the named window, which then apply to all characters that are written into the window with <b>waddch</b>, <b>waddstr</b> and <b>wprintw</b>. Attributes are a property of the character, and move with the character through any scrolling and insert/delete line/character operations. To the extent possible, they are displayed as appropriate modifications to the graphic rendition of characters put on the screen.</p>
<p>These routines do not affect the attributes used when erasing portions of the window. See <b>bkgd</b>(3NCURSES) for functions which modify the attributes used for erasing and clearing.</p> <h3>Window Attributes</h3>
<p>There are two sets of functions:</p>
<ul> <li>functions for manipulating the window attributes and color: <b>wattr_set</b> and <b>wattr_get</b>.</li> <li>functions for manipulating only the window attributes (not color): <b>wattr_on</b> and <b>wattr_off</b>.</li>
</ul>
<p>The <b>wattr_set</b> function sets the current attributes of the given window to <i>attrs</i>, with color specified by <i>pair</i>.</p>
<p>Use <b>wattr_get</b> to retrieve attributes for the given window.</p>
<p>Use <b>attr_on</b> and <b>wattr_on</b> to turn on window attributes, i.e., values logically “or”-ed together in <i>attr</i>, without affecting other attributes. Use <b>attr_off</b> and <b>wattr_off</b> to turn off window attributes, again values logically “or”-ed together in <i>attr</i>, without affecting other attributes.</p> <h3>Legacy Window Attributes</h3>
<p>The X/Open window attribute routines which <i>set</i> or <i>get</i>, turn <i>on</i> or <i>off</i> are extensions of older routines which assume that color pairs are logically “or”-ed into the attribute parameter. These newer routines use similar names, because X/Open simply added an underscore (<b>_</b>) for the newer names.</p>
<p>The <i>int</i> datatype used in the legacy routines is treated as if it is the same size as <i>chtype</i> (used by <b>addch</b>(3NCURSES)). It holds the common video attributes (such as bold, reverse), as well as a few bits for color. Those bits correspond to the <b>A_COLOR</b> symbol. The <b>COLOR_PAIR</b> macro provides a value which can be logically “or”-ed into the attribute parameter. For example, as long as that value fits into the <b>A_COLOR</b> mask, then these calls produce similar results:</p>
 <pre>attrset(A_BOLD | COLOR_PAIR(<i>pair</i>));
attr_set(A_BOLD, <i>pair</i>, NULL);</pre> <p>However, if the value does not fit, then the <b>COLOR_PAIR</b> macro uses only the bits that fit. For example, because in <i>ncurses</i> <b>A_COLOR</b> has eight (8) bits, then <b>COLOR_PAIR(</b><i>259</i><b>)</b> is 4 (i.e., 259 is 4 more than the limit 255).</p>
<p>The <b>PAIR_NUMBER</b> macro extracts a pair number from an <i>int</i> (or <i>chtype</i>). For example, the <i>input</i> and <i>output</i> values in these statements would be the same:</p>
 <pre>int value = A_BOLD | COLOR_PAIR(<i>input</i>);
int <i>output</i> = PAIR_NUMBER(value);</pre> <p>The <b>attrset</b> routine is a legacy feature predating SVr4 <i>curses</i> but kept in X/Open Curses for the same reason that SVr4 <i>curses</i> kept it: compatibility.</p>
<p>The remaining <b>attr</b>* functions operate exactly like the corresponding <b>attr_</b>* functions, except that they take arguments of type <i>int</i> rather than <i>attr_t</i>.</p>
<p>There is no corresponding <b>attrget</b> function as such in X/Open Curses, although <i>ncurses</i> provides <b>getattrs</b> (see <b>legacy</b>(3NCURSES)).</p> <h3>Change Character Rendition</h3>
<p>The routine <b>chgat</b> changes the attributes of a given number of characters starting at the current cursor location of <b>stdscr</b>. It does not update the cursor and does not perform wrapping. A character count of -1 or greater than the remaining window width means to change attributes all the way to the end of the current line. The <b>wchgat</b> function generalizes this to any window; the <b>mvwchgat</b> function does a cursor move before acting.</p>
<p>In these functions, the color <i>pair</i> argument is a color pair index (as in the first argument of <b>init_pair</b>, see <b>color</b>(3NCURSES)).</p> <h3>Change Window Color</h3>
<p>The routine <b>color_set</b> sets the current color of the given window to the foreground/background combination described by the color <i>pair</i> parameter.</p> <h3>Standout</h3>
<p>The routine <b>standout</b> is the same as <b>attron(A_STANDOUT)</b>. The routine <b>standend</b> is the same as <b>attrset(A_NORMAL)</b> or <b>attrset(0)</b>, that is, it turns off all attributes.</p>
<p>X/Open Curses does not mark these “restricted”, because</p>
<ul> <li>they have well established legacy use, and</li> <li>there is no ambiguity about the way the attributes might be combined with a color pair.</li>
</ul> <h3>Video Attributes</h3>
<p>The following video attributes, defined in <i>curses.h</i>, can be passed to <b>attron</b>, <b>attroff</b>, <b>attrset</b>, and logically “or”-ed with characters passed to <b>addch</b>(3NCURSES).</p>
 <table> <tr style="border-bottom-style: solid;"> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>A_NORMAL</b></td> <td>Normal display (no highlight)</td> </tr> <tr> <td><b>A_STANDOUT</b></td> <td>Best highlighting mode available</td> </tr> <tr> <td><b>A_UNDERLINE</b></td> <td>Underlining</td> </tr> <tr> <td><b>A_REVERSE</b></td> <td>Reverse video</td> </tr> <tr> <td><b>A_BLINK</b></td> <td>Blinking</td> </tr> <tr> <td><b>A_DIM</b></td> <td>Half bright</td> </tr> <tr> <td><b>A_BOLD</b></td> <td>Extra bright or bold</td> </tr> <tr> <td><b>A_PROTECT</b></td> <td>Protected mode</td> </tr> <tr> <td><b>A_INVIS</b></td> <td>Invisible or blank mode</td> </tr> <tr> <td><b>A_ALTCHARSET</b></td> <td>Alternate character set</td> </tr> <tr> <td><b>A_ITALIC</b></td> <td>Italics (non-X/Open extension)</td> </tr> <tr> <td><b>A_ATTRIBUTES</b></td> <td>Mask to extract character code</td> </tr> <tr> <td><b>A_CHARTEXT</b></td> <td>Mask to extract attributes</td> </tr> <tr> <td><b>A_COLOR</b></td> <td>Mask to extract color pair identifier</td> </tr>
</table> <p><b>attr_on</b>, <b>attr_off</b>, and <b>attr_set</b> support the foregoing as well as the following additional attributes.</p>
 <table> <tr style="border-bottom-style: solid;"> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>WA_HORIZONTAL</b></td> <td>Horizontal highlight</td> </tr> <tr> <td><b>WA_LEFT</b></td> <td>Left highlight</td> </tr> <tr> <td><b>WA_LOW</b></td> <td>Low highlight</td> </tr> <tr> <td><b>WA_RIGHT</b></td> <td>Right highlight</td> </tr> <tr> <td><b>WA_TOP</b></td> <td>Top highlight</td> </tr> <tr> <td><b>WA_VERTICAL</b></td> <td>Vertical highlight</td> </tr>
</table> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, they return <b>ERR</b> if <i>win</i> is <i>NULL</i>.</p>
<p><b>wcolor_set</b> returns <b>ERR</b> if <i>pair</i> is outside the range <b>0</b>..<b>COLOR_PAIRS-1</b>.</p>
<p><b>wattr_get</b> does <i>not</i> fail if its <i>attrs</i> or <i>pair</i> parameter is <i>NULL</i>.</p>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>attr_on</b>, <b>attr_off</b>, <b>attr_set</b>, <b>wattr_set</b>, <b>chgat</b>, <b>mvchgat</b>, <b>mvwchgat</b>, <b>wchgat</b>, and <b>color_set</b> are part of <i>ncurses</i>'s wide-character API, and are not available in its non-wide-character configuration.</p>
<p><b>attron</b>, <b>wattron</b>, <b>attroff</b>, <b>wattroff</b>, <b>attrset</b>, <b>wattrset</b>, <b>standout</b>, and <b>standend</b> may be implemented as macros.</p>
<p>Color pair values may be logically “or”-ed with attributes if the pair number is less than 256. The alternate functions such as <b>color_set</b> can pass a color pair value directly. However, <i>ncurses</i> ABI 4 and 5 simply logically “or” this value within the alternate functions. You must use <i>ncurses</i> ABI 6 to support more than 256 color pairs.</p> <h2>EXTENSIONS</h2>
<p>This implementation provides the <b>A_ITALIC</b> attribute for terminals which have the <b>enter_italics_mode</b> (<b>sitm</b>) and <b>exit_italics_mode</b> (<b>ritm</b>) capabilities. Italics are not mentioned in X/Open Curses. Unlike the other video attributes, <b>A_ITALIC</b> is unrelated to the <b>set_attributes</b> capabilities. This implementation makes the assumption that <b>exit_attribute_mode</b> may also reset italics.</p>
<p>Each of the functions added by XSI Curses has a parameter <i>opts</i>, which X/Open Curses still (after more than twenty years) documents as reserved for future use, saying that it should be <i>NULL</i>. This implementation uses that parameter in ABI 6 for the functions which have a color pair parameter to support <i>extended color pairs</i>:</p>
<ul> <li>For functions which modify the color, e.g., <b>wattr_set</b> and <b>wattr_on</b>, if <i>opts</i> is set it is treated as a pointer to <i>int</i>, and used to set the color pair instead of the <i>short</i> <i>pair</i> parameter.</li> <li>For functions which retrieve the color, e.g., <b>wattr_get</b>, if <i>opts</i> is set it is treated as a pointer to <i>int</i>, and used to retrieve the color pair as an <i>int</i> value, in addition to retrieving it via the standard pointer to <i>short</i> parameter.</li> <li>For functions which turn attributes off, e.g., <b>wattr_off</b>, the <i>opts</i> parameter is ignored except to check that it is <i>NULL</i>.</li>
</ul> <h2>PORTABILITY</h2>
<p>These functions are described in X/Open Curses Issue 4. It specifies no error conditions for them.</p>
<p>The standard defined the dedicated type for highlights, <i>attr_t</i>, which was not defined in SVr4 <i>curses</i>. The functions taking <i>attr_t</i> arguments were not supported under SVr4.</p>
<p>SVr4 describes the functions not taking <i>attr_t</i> or <i>pair</i> arguments as always returning <b>1</b>.</p>
<p>Very old versions of this library did not force an update of the screen when changing the attributes. Use <b>touchwin</b> to force the screen to match the updated attributes.</p>
<p>X/Open Curses states that whether the traditional functions <b>attron</b>/<b>attroff</b>/<b>attrset</b> can manipulate attributes other than <b>A_BLINK</b>, <b>A_BOLD</b>, <b>A_DIM</b>, <b>A_REVERSE</b>, <b>A_STANDOUT</b>, or <b>A_UNDERLINE</b> is “unspecified”. Under this implementation as well as SVr4 <i>curses</i>, these functions correctly manipulate all other highlights (specifically, <b>A_ALTCHARSET</b>, <b>A_PROTECT</b>, and <b>A_INVIS</b>).</p>
<p>X/Open Curses added these entry points:</p>

<p><b>attr_get</b>, <b>attr_on</b>, <b>attr_off</b>, <b>attr_set</b>, <b>wattr_on</b>, <b>wattr_off</b>, <b>wattr_get</b>, <b>wattr_set</b></p>
<p>The new functions are intended to work with a new series of highlight macros prefixed with <b>WA_</b>. The older macros have direct counterparts in the newer set of names:</p>
 <table> <tr style="border-bottom-style: solid;"> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>WA_NORMAL</b></td> <td>Normal display (no highlight)</td> </tr> <tr> <td><b>WA_STANDOUT</b></td> <td>Best highlighting mode available</td> </tr> <tr> <td><b>WA_UNDERLINE</b></td> <td>Underlining</td> </tr> <tr> <td><b>WA_REVERSE</b></td> <td>Reverse video</td> </tr> <tr> <td><b>WA_BLINK</b></td> <td>Blinking</td> </tr> <tr> <td><b>WA_DIM</b></td> <td>Half bright</td> </tr> <tr> <td><b>WA_BOLD</b></td> <td>Extra bright or bold</td> </tr> <tr> <td><b>WA_ALTCHARSET</b></td> <td>Alternate character set</td> </tr>
</table> <p>X/Open Curses does not assign values to these symbols, nor does it state whether or not they are related to the similarly-named A_NORMAL, etc.:</p>
<ul> <li>X/Open Curses specifies that each pair of corresponding <b>A_</b> and <b>WA_</b>-using functions operates on the same current-highlight information.</li> <li>However, in some implementations, those symbols have unrelated values.</li>
</ul>
<dl> 
 
<dd>For example, the Solaris <i>xpg4</i> (X/Open) <i>curses</i> declares <i>attr_t</i> to be an unsigned short integer (16-bits), while <i>chtype</i> is a unsigned integer (32-bits). The <b>WA_</b> symbols in this case are different from the <b>A_</b> symbols because they are used for a smaller datatype which does not represent <b>A_CHARTEXT</b> or <b>A_COLOR</b>.</dd> 
 
<dd>In this implementation (as in many others), the values happen to be the same because it simplifies copying information between <i>chtype</i> and <i>cchar_t</i> variables.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Because <i>ncurses</i>'s <i>attr_t</i> can hold a color pair (in the <b>A_COLOR</b> field), a call to <b>wattr_on</b>, <b>wattr_off</b>, or <b>wattr_set</b> may alter the window's color. If the color pair information in the attribute parameter is zero, no change is made to the window's color.</dd>
<dd>This is consistent with SVr4 <i>curses</i>; X/Open Curses does not specify this.</dd></dl>
<p>The X/Open Curses extended conformance level adds new highlights <b>A_HORIZONTAL</b>, <b>A_LEFT</b>, <b>A_LOW</b>, <b>A_RIGHT</b>, <b>A_TOP</b>, <b>A_VERTICAL</b> (and corresponding <b>WA_</b> macros for each). As of August 2013, no known terminal provides these highlights (i.e., via the <b>sgr1</b> capability).</p> <h2>HISTORY</h2>
<p>4BSD (1980) used a <i>char</i> to represent each cell of the terminal screen. It assumed 7-bit character codes, employing the eighth bit of a byte to represent a <i>standout</i> attribute (often implemented as bold and/or reverse video). It introduced <i>standout</i>, <i>standend</i>, <i>wstandout</i>, and <i>wstandend</i> functions to manipulate this bit. Despite their inflexibility, they carried over into System V <i>curses</i> and ultimately X/Open Curses due to their pervasive use in legacy applications. While some 1980s terminals supported a variety of video attributes, BSD <i>curses</i> could do nothing with them.</p>
<p>SVr2 (1984) provided an improved <i>curses</i> library, introducing <i>chtype</i> to create the abstract notion of a <i>curses</i> character; this was by default an <i>unsigned short</i>, with a provision for compile-time redefinition to other integral types (a freedom not necessarily available to users of shared libraries, and in any event a source license was necessary to exercise it). It added the functions <i>attron</i>, <i>attroff</i>, <i>attrset</i>, <i>wattron</i>, <i>wattroff</i>, and <i>wattrset</i>, and defined the <i>A_</i> macros listed above (except for <i>A_ITALIC</i> and <i>A_COLOR</i>) for use by applications to manipulate other attributes. The values of these macros were not necessarily the same in different systems, even among those certified as System V.</p>
<p>SVr3.2 (1988) added the <i>A_COLOR</i> macro along with a color system; see <b>color</b>(3NCURSES).</p>
<p>X/Open Curses Issue 4 (1995) is largely based on SVr4 <i>curses</i>, but recognized that the <i>wchar_t</i> type of ISO C95 was intended to house only a single character code, not a sequence of codes combining with a base character, let alone could it reliably offer room for a color pair identifier and a set of attribute bits with a potential for further growth — thus the standard invented the <i>curses</i> complex character type <i>cchar_t</i> and a separate type <i>attr_t</i> for storage of attribute bits. The new types brought along several new functions to manipulate them, some corresponding to existing <i>chtype</i>-based functions (<i>attr_on</i>, <i>attr_off</i>, <i>attr_set</i>, <i>wattr_on</i>, <i>wattr_off</i>, and <i>wattr_set</i>), and some new (<i>chgat</i> and its variants, <i>color_set</i>, and <i>wcolor_set</i>).</p>
<p>Different Unix systems used differently sized bit fields in <i>chtype</i> for the character code and the color pair identifier, and took into account platforms' different integer sizes (32- versus 64-bit).</p>
<p>The following table showing the number of bits for <i>A_COLOR</i> and <i>A_CHARTEXT</i> was gleaned from the <i>curses</i> header files for various operating systems and architectures. The inferred architecture and notes reflect the format and size of the defined constants as well as clues such as the alternate character set implementation. A 32-bit library can be used on a 64-bit system, but not necessarily the converse.</p>

<table> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td colspan="2" style="text-align: center;"><b>Bits</b></td> <td><b></b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>Year</b></td> <td><b>System</b></td> <td><b>Arch</b></td> <td><b>Color</b></td> <td><b>Char</b></td> <td><b>Notes</b></td> </tr> <tr> <td>1992</td> <td>Solaris 5.2</td> <td>32</td> <td>6</td> <td>17</td> <td>SVr4 <i>curses</i></td> </tr> <tr> <td>1992</td> <td>HP-UX 9</td> <td>32</td> <td>no</td> <td>8</td> <td>SVr2 <i>curses</i></td> </tr> <tr> <td>1992</td> <td>AIX 3.2</td> <td>32</td> <td>no</td> <td>23</td> <td>SVr2 <i>curses</i></td> </tr> <tr> <td>1994</td> <td>OSF/1 r3</td> <td>32</td> <td>no</td> <td>23</td> <td>SVr2 <i>curses</i></td> </tr> <tr> <td>1995</td> <td>HP-UX 10.00</td> <td>32</td> <td>6</td> <td>16</td> <td>SVr3 <i>curses_colr</i></td> </tr> <tr> <td>1995</td> <td>HP-UX 10.00</td> <td>32</td> <td>6</td> <td>8</td> <td>SVr4, X/Open <i>curses</i></td> </tr> <tr> <td>1995</td> <td>Solaris 5.4</td> <td>32/64</td> <td>7</td> <td>16</td> <td>X/Open <i>curses</i></td> </tr> <tr> <td>1996</td> <td>AIX 4.2</td> <td>32</td> <td>7</td> <td>16</td> <td>X/Open <i>curses</i></td> </tr> <tr> <td>1996</td> <td>OSF/1 r4</td> <td>32</td> <td>6</td> <td>16</td> <td>X/Open <i>curses</i></td> </tr> <tr> <td>1997</td> <td>HP-UX 11.00</td> <td>32</td> <td>6</td> <td>8</td> <td>X/Open <i>curses</i></td> </tr> <tr> <td>2000</td> <td>UWIN</td> <td>32/64</td> <td>7/31</td> <td>16</td> <td>uses <i>chtype</i></td> </tr>
</table>
<p>Notes:</p> <p>Regarding HP-UX,</p>
<ul> <li>HP-UX 10.20 (1996) added support for 64-bit PA-RISC processors in 1996.</li> <li>HP-UX 10.30 (1997) marked “curses_colr” obsolete. That version of <i>curses</i> was dropped with HP-UX 11.30 in 2006.</li>
</ul>
<p>Regarding OSF/1 (and Tru64),</p>
<ul> <li>These used 64-bit hardware. Like <i>ncurses</i>, the OSF/1 <i>curses</i> interface is not customized for 32-bit and 64-bit versions.</li> <li>Unlike other systems which evolved from AT&amp;T code, OSF/1 provided a new implementation for X/Open Curses.</li>
</ul>
<p>Regarding Solaris,</p>
<ul> <li>The initial release of Solaris was in 1992.</li> <li>Its XPG4 (X/Open Curses-conforming) <i>xcurses</i> library was developed by Mortice Kern Systems from 1990 to 1995. Sun's copyright began in 1996.</li> <li>Sun updated the X/Open Curses interface after 64-bit support was introduced in 1997, but did not modify the SVr4 <i>curses</i> interface.</li>
</ul>
<p>Regarding UWIN,</p>
<ul> <li>Development of the <i>curses</i> library began in 1991, stopped in 2000.</li> <li>Color support was added in 1998.</li> <li>The library uses only <i>chtype</i> (not <i>cchar_t</i>).</li>
</ul> <p>Once X/Open Curses was adopted in the mid-1990s, the constraint of a 32-bit interface with many colors and wide-characters for <i>chtype</i> became a moot point. The <i>cchar_t</i> structure (whose size and members are not specified in X/Open Curses) could be extended as needed.</p>
<p>Other interfaces are rarely used now.</p>
<ul> <li>BSD <i>curses</i> was improved slightly in 1993/1994 using Keith Bostic's modification to make the library 8-bit clean for <i>nvi</i>(1). He moved the <i>standout</i> attribute to a structure member. The resulting 4.4BSD <i>curses</i> was replaced by <i>ncurses</i> over the next ten years.</li> <li>UWIN has been defunct since 2012.</li>
</ul>
<p><i>ncurses</i> 6.0 (2015) added the <i>A_ITALIC</i> macro.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>addstr</b>(3NCURSES), <b>bkgd</b>(3NCURSES), <b>printw</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>

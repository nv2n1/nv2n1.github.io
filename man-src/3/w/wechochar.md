---
title: "wechochar(3)"
name: "wechochar"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wechochar/"
description: "addch, waddch, mvaddch, mvwaddch, echochar, wechochar – add a curses character to a window and advance the cursor"
---

<p><b>addch</b>, <b>waddch</b>, <b>mvaddch</b>, <b>mvwaddch</b>, <b>echochar</b>, <b>wechochar</b> - add a <i>curses</i> character to a window and advance the cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int addch(const chtype ch);
int waddch(WINDOW * win, const chtype ch);
int mvaddch(int y, int x, const chtype ch);
int mvwaddch(WINDOW * win, int y, int x, const chtype ch);
int echochar(const chtype ch);
int wechochar(WINDOW * win, const chtype ch);
/* (integer) constants */
/* ... */ ACS_BLOCK;
/* ... */ ACS_BOARD;
/* ... */ ACS_BTEE;
/* ... */ ACS_BULLET;
/* ... */ ACS_CKBOARD;
/* ... */ ACS_DARROW;
/* ... */ ACS_DEGREE;
/* ... */ ACS_DIAMOND;
/* ... */ ACS_HLINE;
/* ... */ ACS_LANTERN;
/* ... */ ACS_LARROW;
/* ... */ ACS_LLCORNER;
/* ... */ ACS_LRCORNER;
/* ... */ ACS_LTEE;
/* ... */ ACS_PLMINUS;
/* ... */ ACS_PLUS;
/* ... */ ACS_RARROW;
/* ... */ ACS_RTEE;
/* ... */ ACS_S1;
/* ... */ ACS_S9;
/* ... */ ACS_TTEE;
/* ... */ ACS_UARROW;
/* ... */ ACS_ULCORNER;
/* ... */ ACS_URCORNER;
/* ... */ ACS_VLINE;
/* extensions */
/* ... */ ACS_GEQUAL;
/* ... */ ACS_LEQUAL;
/* ... */ ACS_NEQUAL;
/* ... */ ACS_PI;
/* ... */ ACS_S3;
/* ... */ ACS_S7;
/* ... */ ACS_STERLING;</code></pre><h2>DESCRIPTION</h2> <h3>waddch</h3>
<p><b>waddch</b> writes the <i>curses</i> character <i>ch</i> to the window <i>win</i>, then advances the cursor position, analogously to the standard C library's <i><a href="/docs/linux/man/3-putchar/">putchar</a></i>(3). <b>ncurses</b>(3NCURSES) describes the variants of this function.</p>
<p>Construct a <i>curses</i> character from a <i>char</i> by assignment or typecast. Subsection “Video Attributes” of <b>attron</b>(3NCURSES) describes how to manipulate its attributes and color pair. (A color pair selection is not honored unless initialized; see <b>start_color</b>(3NCURSES).)</p>
<p>The object or expression <i>ch</i> may contain attributes and/or a color pair identifier. (A <i>chtype</i> can be copied from place to place using <b>winch</b>(3NCURSES) and <b>waddch</b>.) <i>curses</i> defines constants to aid the manipulation of character attributes; see <b>attr</b>(3NCURSES). A <i>ch</i> whose character component is a space, and whose only attribute is <b>A_NORMAL</b>, is a <i>blank character</i>, and therefore combines with the window's background character; see <b>bkgd</b>(3NCURSES).</p>
<p>If <i>ch</i> is a backspace, carriage return, line feed, or tab, the cursor moves appropriately within the window.</p>
<ul> <li>Backspace moves the cursor one character left; at the left margin of a window, it does nothing.</li> <li>Carriage return moves the cursor to the left margin on the same line of the window.</li> <li>Line feed does a <b>clrtoeol</b>(3NCURSES), then advances as if from the right margin.</li> <li>Tab advances the cursor to the next tab stop (possibly on the next line); these are placed at every eighth column by default.</li>
</ul>
<dl> 
 
<dd>Alter the tab interval with the <b>TABSIZE</b> extension; see <b>curses_variables</b>(3NCURSES).</dd>
</dl>
<p>If <i>ch</i> is any other nonprintable character, <i>curses</i> draws it in printable form using the same convention as <b>unctrl</b>(3NCURSES). Calling <b>winch</b>(3NCURSES) on the location of a nonprintable character does not return the character itself, but its <b>unctrl</b>(3NCURSES) representation.</p>
<p>Adding printable characters with <b>waddch</b> causes it to wrap at the right margin of the window:</p>
<ul> <li>If the cursor is not at the bottom of the scrolling region and advancement occurs at the right margin, the cursor automatically wraps to the beginning of the next line.</li> <li>If the cursor is at the bottom of the scrolling region when advancement occurs at the right margin, and <b>scrollok</b>(3NCURSES) is enabled for <i>win</i>, the scrolling region scrolls up one line and the cursor wraps as above. Otherwise, advancement and scrolling do not occur, and <b>waddch</b> returns <b>ERR</b>.</li>
</ul>
<p>A window's margins may coincide with the screen boundaries. This may be a problem when <i>ncurses</i> updates the screen to match the curses window. When their right and bottom margins coincide, <i>ncurses</i> uses different strategies to handle the variations of scrolling and wrapping at the lower-right corner by depending on the terminal capabilities:</p>
<ul> <li>If the terminal does not automatically wrap as characters are added at the right margin (i.e., auto right margins), <i>ncurses</i> writes the character directly.</li> <li>If the terminal has auto right margins, but also has capabilities for turning auto margins off and on, <i>ncurses</i> turns the auto margin feature off temporarily when writing to the lower-right corner.</li> <li>If the terminal has an insertion mode which can be turned off and on, <i>ncurses</i> writes the character just before the lower-right corner, and then inserts a character to push the update into the corner.</li>
</ul> <h3>wechochar</h3>
<p><b>echochar</b> and <b>wechochar</b> are equivalent to calling (<b>w</b>)<b>addch</b> followed by (<b>w</b>)<b>refresh</b> on <b>stdscr</b> or the specified window. <i>curses</i> interprets these functions as a hint to its optimizer that only a single character cell in the window is being altered between refreshes; for non-control characters, a considerable performance gain may be enjoyed by employing them.</p> <h3>Forms-Drawing Characters</h3>
<p><i>curses</i> defines macros starting with <b>ACS_</b> that can be used with <b>waddch</b> to write line-drawing and other symbols to the screen. <i>ncurses</i> terms these <i>forms-drawing characters.</i> <i>curses</i> uses the ACS default listed below if the terminal type lacks the <b>acs_chars</b> (<b>acsc</b>) capability; that capability does not define a replacement for the character; or if the terminal type and locale configuration require Unicode to access these characters, but the library is unable to use Unicode. The “acsc char” column corresponds to how the characters are specified in the <b>acs_chars</b> (<b>acsc</b>) string capability, and the characters in it may appear on the screen if the terminal type's database entry incorrectly advertises ACS support. The name “ACS” originates in the Alternate Character Set feature of the DEC VT100 terminal.</p>

<table> <tr> <td><b></b></td> <td><b>ACS</b></td> <td><b>acsc</b></td> <td><b></b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>Symbol</b></td> <td><b>Default</b></td> <td><b>char</b></td> <td><b>Glyph Name</b></td> </tr> <tr> <td><b>ACS_BLOCK</b></td> <td>#</td> <td>0</td> <td>solid square block</td> </tr> <tr> <td><b>ACS_BOARD</b></td> <td>#</td> <td>h</td> <td>board of squares</td> </tr> <tr> <td><b>ACS_BTEE</b></td> <td>+</td> <td>v</td> <td>bottom tee</td> </tr> <tr> <td><b>ACS_BULLET</b></td> <td>o</td> <td>~</td> <td>bullet</td> </tr> <tr> <td><b>ACS_CKBOARD</b></td> <td>:</td> <td>a</td> <td>checker board (stipple)</td> </tr> <tr> <td><b>ACS_DARROW</b></td> <td>v</td> <td>.</td> <td>arrow pointing down</td> </tr> <tr> <td><b>ACS_DEGREE</b></td> <td>'</td> <td>f</td> <td>degree symbol</td> </tr> <tr> <td><b>ACS_DIAMOND</b></td> <td>+</td> <td>`</td> <td>diamond</td> </tr> <tr> <td><b>ACS_GEQUAL</b></td> <td>&gt;</td> <td>&gt;</td> <td>greater-than-or-equal-to</td> </tr> <tr> <td><b>ACS_HLINE</b></td> <td>-</td> <td>q</td> <td>horizontal line</td> </tr> <tr> <td><b>ACS_LANTERN</b></td> <td>#</td> <td>i</td> <td>lantern symbol</td> </tr> <tr> <td><b>ACS_LARROW</b></td> <td>&lt;</td> <td>,</td> <td>arrow pointing left</td> </tr> <tr> <td><b>ACS_LEQUAL</b></td> <td>&lt;</td> <td>y</td> <td>less-than-or-equal-to</td> </tr> <tr> <td><b>ACS_LLCORNER</b></td> <td>+</td> <td>m</td> <td>lower left-hand corner</td> </tr> <tr> <td><b>ACS_LRCORNER</b></td> <td>+</td> <td>j</td> <td>lower right-hand corner</td> </tr> <tr> <td><b>ACS_LTEE</b></td> <td>+</td> <td>t</td> <td>left tee</td> </tr> <tr> <td><b>ACS_NEQUAL</b></td> <td>!</td> <td>|</td> <td>not-equal</td> </tr> <tr> <td><b>ACS_PI</b></td> <td>*</td> <td>{</td> <td>greek pi</td> </tr> <tr> <td><b>ACS_PLMINUS</b></td> <td>#</td> <td>g</td> <td>plus/minus</td> </tr> <tr> <td><b>ACS_PLUS</b></td> <td>+</td> <td>n</td> <td>plus</td> </tr> <tr> <td><b>ACS_RARROW</b></td> <td>&gt;</td> <td>+</td> <td>arrow pointing right</td> </tr> <tr> <td><b>ACS_RTEE</b></td> <td>+</td> <td>u</td> <td>right tee</td> </tr> <tr> <td><b>ACS_S1</b></td> <td>-</td> <td>o</td> <td>scan line 1</td> </tr> <tr> <td><b>ACS_S3</b></td> <td>-</td> <td>p</td> <td>scan line 3</td> </tr> <tr> <td><b>ACS_S7</b></td> <td>-</td> <td>r</td> <td>scan line 7</td> </tr> <tr> <td><b>ACS_S9</b></td> <td>_</td> <td>s</td> <td>scan line 9</td> </tr> <tr> <td><b>ACS_STERLING</b></td> <td>f</td> <td>}</td> <td>pound-sterling symbol</td> </tr> <tr> <td><b>ACS_TTEE</b></td> <td>+</td> <td>w</td> <td>top tee</td> </tr> <tr> <td><b>ACS_UARROW</b></td> <td>^</td> <td>-</td> <td>arrow pointing up</td> </tr> <tr> <td><b>ACS_ULCORNER</b></td> <td>+</td> <td>l</td> <td>upper left-hand corner</td> </tr> <tr> <td><b>ACS_URCORNER</b></td> <td>+</td> <td>k</td> <td>upper right-hand corner</td> </tr> <tr> <td><b>ACS_VLINE</b></td> <td>|</td> <td>x</td> <td>vertical line</td> </tr>
</table> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer,</li> <li>wrapping to a new line is impossible because <b>scrollok</b>(3NCURSES) has not been called on <i>win</i> (or <b>stdscr</b>, as applicable) when a write to its bottom right location is attempted, or</li> <li>it is not possible to add a complete character at the cursor position.</li>
</ul>
<p>The last may be due to different causes:</p>
<ul> <li>conversion of a wide character to a multibyte character sequence can fail, or</li> <li>at least one of the bytes resulting from wide character conversion to a multibyte character sequence cannot be added to the window. See section “PORTABILITY” below regarding the use of <b>waddch</b> with wide characters.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>addch</b>, <b>mvaddch</b>, <b>mvwaddch</b>, and <b>echochar</b> may be implemented as macros.</p> <h2>EXTENSIONS</h2>
<p>The symbols <i>ACS_S3</i>, <i>ACS_S7</i>, <i>ACS_LEQUAL</i>, <i>ACS_GEQUAL</i>, <i>ACS_PI</i>, <i>ACS_NEQUAL</i>, and <i>ACS_STERLING</i> were not documented in any publicly released System V and are not standard. However, many publicly available <i>terminfo</i> entries include <b>acs_chars</b> (<b>acsc</b>) capabilities in which their key characters (<b>pryz{|}</b>) are embedded, and a second-hand list of their character descriptions has come to light, which identifies them as VT100 special characters.</p>
<p>The DEC Special Character and Line Drawing Set (VT100) is indexed by an ASCII character in the range 96 (`) to 126 (~). That index character is part of the definition for the curses <b>ACS_</b> symbols. The VT100 special characters can be categorized in three groups:</p>
<ul> <li>useful graphic symbols with a standard <b>ACS_</b> symbol, (e.g., the line-drawing symbols),</li> <li>possibly useful characters (these non-standard symbols),</li> <li>representations of control characters (e.g., newline and vertical tabulation).</li>
</ul>
<p>A few <b>ACS_</b> symbols do not fit into DEC's VT100 scheme. The AT&amp;T Teletype 5410v1 arrow symbols and <b>ACS_BLOCK</b> use indices outside the range 96 to 126. Two of the Teletype symbols use indices in that range, with different meaning versus the VT100:</p>
<ul> <li><b>ACS_BOARD</b> corresponds to the VT100 symbol for newline</li> <li><b>ACS_LANTERN</b> corresponds to the VT100 symbol for vertical tabulation</li>
</ul>
<p>AT&amp;T defined <b>ACS_</b> names for the most useful graphic symbols, as well as for its own. Its header file commented:</p>

<pre>/*
 * Standard alternate character set.  The current ACS world is
 * evolving, so we support only a widely available subset: the
 * line drawing characters from the VT100, plus a few from the
 * Teletype 5410v1.  Eventually there may be support of more
 * sophisticated ACS line drawing, such as that in the Teletype
 * 5410, the HP line drawing set, and the like.  There may be
 * support for some non line oriented characters as well.
 *
 * Line drawing ACS names are of the form ACS_trbl, where t is
 * the top, r is the right, b is the bottom, and l is the left.
 * t, r, b, and l might be B (blank), S (single), D (double), or
 * T (thick).  The subset defined here only uses B and S.
 */</pre>
<p>Although these less-useful graphic symbols were not given names, they were used in <i>terminfo</i> entries. The <i>ncurses</i> developers invented ACS-prefixed names for them.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>The defaults specified for forms-drawing characters apply in the POSIX locale.</p> <h3>ACS Symbols</h3>
<p>X/Open Curses states that the <i>ACS_</i> definitions are <i>char</i> constants. Some implementations are problematic.</p>
<dl> 
<dt>•</dt> 
<dd>Solaris <i>curses</i>, for example, defines the ACS symbols as constants; others define them as elements of an array.</dd>
<dd>SVr4 used an array, <i>acs_map</i>, as does <i>ncurses</i>. NetBSD <i>curses</i> also uses an array, actually named <i>_acs_char</i>, with a “#define” for compatibility.</dd></dl>
<ul> <li>HP-UX <i>curses</i> equates some of the <i>ACS_</i> symbols to the analogous <i>WACS_</i> symbols as if the <i>ACS_</i> symbols were wide characters (see <b>add_wch</b>(3NCURSES)). The misdefined symbols are the arrows and others that are not used for line drawing.</li> <li>X/Open Curses (Issues 2 through 7) has a typographical error for the <i>ACS_LANTERN</i> symbol, equating its “VT100+ Character” to “I” (capital I), while the header files for SVr4 <i>curses</i> and other implementations use “i” (small i).</li>
</ul>
<dl> 
 
<dd>None of the terminal descriptions on Unix platforms use uppercase I, except for Solaris (in its <i>terminfo</i> entry for <i><a href="/docs/linux/man/1-screen/">screen</a></i>(1), apparently based on the X/Open documentation around 1995). On the other hand, its <b>gs6300</b> (AT&amp;T PC6300 with EMOTS Terminal Emulator) description uses lowercase i.</dd>
</dl>
<p>The <i>displayed</i> values of <i>ACS_</i> constants depend on</p>
<ul> <li>the <i>ncurses</i> ABI — for example, wide-character versus non-wide-character configurations (the former is capable of displaying Unicode while the latter is not), and</li> <li>whether the locale uses UTF-8 encoding.</li>
</ul>
<p>In certain cases, the terminal is unable to display forms-drawing characters <i>except</i> by using UTF-8; see the discussion of the <i>NCURSES_NO_UTF8_ACS</i> environment variable in <b>ncurses</b>(3NCURSES).</p> <h3>Character Set</h3>
<p>X/Open Curses assumes that the parameter passed to <i>waddch</i> contains a single character. That character may have been more than eight bits wide in an SVr3 or SVr4 implementation, but X/Open Curses leaves the width of a non-wide character code unspecified. The standard further does not specify the internal structure of a <i>chtype</i>, though the use of bitwise operators to combine the character code with attributes and a color pair identifier into a <i>chtype</i> for passage to <i>waddch</i> is common. A portable application uses only the macros discussed in <b>attr</b>(3NCURSES) to manipulate a <i>chtype</i>.</p>
<p>In <i>ncurses</i>, <i>chtype</i> holds an eight-bit character, but the library allows a multibyte character sequence to be passed via a succession of calls to <i>waddch</i>. Other implementations do not; a <i>waddch</i> call transmits exactly one character, which may be rendered in one or more screen locations depending on whether it is printable (see <b>unctrl</b>(3NCURSES)). Depending on the locale, <i>ncurses</i> inspects the byte passed in each <i>waddch</i> call and checks whether the latest call continues a multibyte character. When a character is <i>complete</i>, <i>ncurses</i> displays the character and advances the cursor. If the calling application interrupts the succession of bytes in a multibyte character sequence by changing the current location — for example, with <b>wmove</b>(3NCURSES) — <i>ncurses</i> discards the incomplete character.</p>
<p>For portability to other implementations, do not rely upon the foregoing behavior. Check whether a character can be represented as a single byte in the current locale.</p>
<ul> <li>If it can, call either <i>waddch</i> or <i>wadd_wch</i>.</li> <li>If it cannot, use only <i>wadd_wch</i>.</li>
</ul> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>waddch</i> and its variants.</p>
<p>SVr3 (1987) added the <i>echochar</i> and <i>wechochar</i> functions and most of the <i>ACS_</i> constants, except for <i>ACS_GEQUAL</i>, <i>ACS_LEQUAL</i>, <i>ACS_NEQUAL</i>, <i>ACS_PI</i>, <i>ACS_S3</i>, <i>ACS_S7</i>, and <i>ACS_STERLING</i>.</p>
<p><i>ncurses</i> 1.9.6 (1995) furnished the remaining <i>ACS_</i> constants.</p> <h2>SEE ALSO</h2>
<p><b>add_wch</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its wide-character configuration (<i>ncursesw</i>).</p>
<p><b>ncurses</b>(3NCURSES), <b>addchstr</b>(3NCURSES), <b>addstr</b>(3NCURSES), <b>attr</b>(3NCURSES), <b>bkgd</b>(3NCURSES), <b>clear</b>(3NCURSES), <b>inch</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b><a href="/docs/linux/man/3-putchar/">putchar</a></b>(3)</p>

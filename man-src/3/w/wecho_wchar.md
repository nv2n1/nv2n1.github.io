---
title: "wecho_wchar(3)"
name: "wecho_wchar"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wecho_wchar/"
description: "add_wch, wadd_wch, mvadd_wch, mvwadd_wch, echo_wchar, wecho_wchar – add a curses complex character to a window, possibly advancing the cursor"
---

<p><b>add_wch</b>, <b>wadd_wch</b>, <b>mvadd_wch</b>, <b>mvwadd_wch</b>, <b>echo_wchar</b>, <b>wecho_wchar</b> - add a <i>curses</i> complex character to a window, possibly advancing the cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int add_wch(const cchar_t * wch);
int wadd_wch(WINDOW * win, const cchar_t * wch);
int mvadd_wch(int y, int x, const cchar_t * wch);
int mvwadd_wch(WINDOW * win, int y, int x, const cchar_t * wch);
int echo_wchar(const cchar_t * wch);
int wecho_wchar(WINDOW * win, const cchar_t *wch);
/* (integer) constants */
/* ... */ WACS_BLOCK;
/* ... */ WACS_BOARD;
/* ... */ WACS_BTEE;
/* ... */ WACS_BULLET;
/* ... */ WACS_CKBOARD;
/* ... */ WACS_DARROW;
/* ... */ WACS_DEGREE;
/* ... */ WACS_DIAMOND;
/* ... */ WACS_HLINE;
/* ... */ WACS_LANTERN;
/* ... */ WACS_LARROW;
/* ... */ WACS_LLCORNER;
/* ... */ WACS_LRCORNER;
/* ... */ WACS_LTEE;
/* ... */ WACS_PLMINUS;
/* ... */ WACS_PLUS;
/* ... */ WACS_RARROW;
/* ... */ WACS_RTEE;
/* ... */ WACS_S1;
/* ... */ WACS_S9;
/* ... */ WACS_TTEE;
/* ... */ WACS_UARROW;
/* ... */ WACS_ULCORNER;
/* ... */ WACS_URCORNER;
/* ... */ WACS_VLINE;
/* extensions */
/* ... */ WACS_GEQUAL;
/* ... */ WACS_LEQUAL;
/* ... */ WACS_NEQUAL;
/* ... */ WACS_PI;
/* ... */ WACS_S3;
/* ... */ WACS_S7;
/* ... */ WACS_STERLING;
/* extensions for thick lines */
/* ... */ WACS_T_BTEE;
/* ... */ WACS_T_HLINE;
/* ... */ WACS_T_LLCORNER;
/* ... */ WACS_T_LRCORNER;
/* ... */ WACS_T_LTEE;
/* ... */ WACS_T_PLUS;
/* ... */ WACS_T_RTEE;
/* ... */ WACS_T_TTEE;
/* ... */ WACS_T_ULCORNER;
/* ... */ WACS_T_URCORNER;
/* ... */ WACS_T_VLINE;
/* extensions for double lines */
/* ... */ WACS_D_BTEE;
/* ... */ WACS_D_HLINE;
/* ... */ WACS_D_LLCORNER;
/* ... */ WACS_D_LRCORNER;
/* ... */ WACS_D_LTEE;
/* ... */ WACS_D_PLUS;
/* ... */ WACS_D_RTEE;
/* ... */ WACS_D_TTEE;
/* ... */ WACS_D_ULCORNER;
/* ... */ WACS_D_URCORNER;
/* ... */ WACS_D_VLINE;</code></pre><h2>DESCRIPTION</h2> <h3>wadd_wch</h3>
<p><b>wadd_wch</b> writes the <i>curses</i> complex character <i>wch</i> to the window <i>win</i>, then may advance the cursor position, analogously to the standard C library's <i><a href="/docs/linux/man/3-putwchar/">putwchar</a></i>(3). <b>ncurses</b>(3NCURSES) describes the variants of this function.</p>
<p>Construct a <i>curses</i> complex character from a <i>wchar_t</i> with <b>setcchar</b>(3NCURSES). A <i>cchar_t</i> can be copied from place to place using <b>win_wch</b>(3NCURSES) and <b>wadd_wch</b>. <i>curses</i> defines constants to aid the manipulation of character attributes; see <b>attr</b>(3NCURSES). A complex character whose only character component is a wide space, and whose only attribute is <b>WA_NORMAL</b>, is a <i>blank character</i>, and therefore combines with the window's background character; see <b>bkgrnd</b>(3NCURSES).</p>
<p>Much behavior depends on whether the wide characters in <i>wch</i> are spacing or non-spacing; see subsection “Complex Characters” below.</p>
<ul> <li>If <i>wch</i> contains a spacing character, then any character at the cursor is first removed. The complex character <i>wch</i>, with its attributes and color pair identifier, becomes the <i>base</i> of the <i>active complex character</i>.</li> <li>If <i>wch</i> contains only non-spacing characters, they are combined with the active complex character. <i>curses</i> ignores its attributes and color pair identifier, and does not advance the cursor.</li>
</ul>
<p>Further non-spacing characters added with <b>wadd_wch</b> are not written at the new cursor position but combine with the active complex character until another spacing character is written to the window or the cursor is moved.</p>
<p>If <i>wch</i> is a backspace, carriage return, line feed, or tab, the cursor moves appropriately within the window.</p>
<ul> <li>Backspace moves the cursor one character left; at the left margin of a window, it does nothing.</li> <li>Carriage return moves the cursor to the left margin on the same line of the window.</li> <li>Line feed does a <b>clrtoeol</b>(3NCURSES), then advances as if from the right margin.</li> <li>Tab advances the cursor to the next tab stop (possibly on the next line); these are placed at every eighth column by default.</li>
</ul>
<dl> 
 
<dd>Alter the tab interval with the <b>TABSIZE</b> extension; see <b>curses_variables</b>(3NCURSES).</dd>
</dl>
<p>If <i>wch</i> is any other nonprintable character, <i>curses</i> draws it in printable form using the same convention as <b>wunctrl</b>(3NCURSES). Calling <b>win_wch</b>(3NCURSES) on the location of a nonprintable character does not retrieve the character itself, but its <b>wunctrl</b>(3NCURSES) representation.</p>
<p>Adding spacing characters with <b>wadd_wch</b> causes it to wrap at the right margin of the window:</p>
<ul> <li>If the cursor is not at the bottom of the scrolling region and advancement occurs at the right margin, the cursor automatically wraps to the beginning of the next line.</li> <li>If the cursor is at the bottom of the scrolling region when advancement occurs at the right margin, and <b>scrollok</b>(3NCURSES) is enabled for <i>win</i>, the scrolling region scrolls up one line and the cursor wraps as above. Otherwise, advancement and scrolling do not occur, and <b>wadd_wch</b> returns <b>ERR</b>.</li>
</ul>
<p>A window's margins may coincide with the screen boundaries. This may be a problem when <i>ncurses</i> updates the screen to match the curses window. When their right and bottom margins coincide, <i>ncurses</i> uses different strategies to handle the variations of scrolling and wrapping at the lower-right corner by depending on the terminal capabilities:</p>
<ul> <li>If the terminal does not automatically wrap as characters are added at the right margin (i.e., auto right margins), <i>ncurses</i> writes the character directly.</li> <li>If the terminal has auto right margins, but also has capabilities for turning auto margins off and on, <i>ncurses</i> turns the auto margin feature off temporarily when writing to the lower-right corner.</li> <li>If the terminal has an insertion mode which can be turned off and on, <i>ncurses</i> writes the character just before the lower-right corner, and then inserts a character to push the update into the corner.</li>
</ul> <h3>wecho_wchar</h3>
<p><b>echo_wchar</b> and <b>wecho_wchar</b> are equivalent to calling (<b>w</b>)<b>add_wch</b> followed by (<b>w</b>)<b>refresh</b> on <b>stdscr</b> or the specified window. <i>curses</i> interprets these functions as a hint that only a single (complex) character is being output; for non-control characters, a considerable performance gain may be enjoyed by employing them.</p> <h3>Forms-Drawing Characters</h3>
<p><i>curses</i> defines macros starting with <b>WACS_</b> that can be used with <b>wadd_wch</b> to write line-drawing and other symbols to the screen. <i>ncurses</i> terms these <i>forms-drawing characters.</i> <i>curses</i> uses the ACS default listed below if the terminal type lacks the <b>acs_chars</b> (<b>acsc</b>) capability; that capability does not define a replacement for the character; or if the terminal type and locale configuration require Unicode to access these characters, but the library is unable to use Unicode. The “acsc char” column corresponds to how the characters are specified in the <b>acs_chars</b> (<b>acsc</b>) string capability, and the characters in it may appear on the screen if the terminal type's database entry incorrectly advertises ACS support. The name “ACS” originates in the Alternate Character Set feature of the DEC VT100 terminal.</p>

<table> <tr> <td><b></b></td> <td><b>Unicode</b></td> <td><b>ACS</b></td> <td><b>acsc</b></td> <td><b></b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>Symbol</b></td> <td><b>Default</b></td> <td><b>Default</b></td> <td><b>char</b></td> <td><b>Glyph Name</b></td> </tr> <tr> <td><b>WACS_BLOCK</b></td> <td>U+25ae</td> <td>#</td> <td>0</td> <td>solid square block</td> </tr> <tr> <td><b>WACS_BOARD</b></td> <td>U+2592</td> <td>#</td> <td>h</td> <td>board of squares</td> </tr> <tr> <td><b>WACS_BTEE</b></td> <td>U+2534</td> <td>+</td> <td>v</td> <td>bottom tee</td> </tr> <tr> <td><b>WACS_BULLET</b></td> <td>U+00b7</td> <td>o</td> <td>~</td> <td>bullet</td> </tr> <tr> <td><b>WACS_CKBOARD</b></td> <td>U+2592</td> <td>:</td> <td>a</td> <td>checker board (stipple)</td> </tr> <tr> <td><b>WACS_DARROW</b></td> <td>U+2193</td> <td>v</td> <td>.</td> <td>arrow pointing down</td> </tr> <tr> <td><b>WACS_DEGREE</b></td> <td>U+00b0</td> <td>'</td> <td>f</td> <td>degree symbol</td> </tr> <tr> <td><b>WACS_DIAMOND</b></td> <td>U+25c6</td> <td>+</td> <td>`</td> <td>diamond</td> </tr> <tr> <td><b>WACS_GEQUAL</b></td> <td>U+2265</td> <td>&gt;</td> <td>&gt;</td> <td>greater-than-or-equal-to</td> </tr> <tr> <td><b>WACS_HLINE</b></td> <td>U+2500</td> <td>-</td> <td>q</td> <td>horizontal line</td> </tr> <tr> <td><b>WACS_LANTERN</b></td> <td>U+2603</td> <td>#</td> <td>i</td> <td>lantern symbol</td> </tr> <tr> <td><b>WACS_LARROW</b></td> <td>U+2190</td> <td>&lt;</td> <td>,</td> <td>arrow pointing left</td> </tr> <tr> <td><b>WACS_LEQUAL</b></td> <td>U+2264</td> <td>&lt;</td> <td>y</td> <td>less-than-or-equal-to</td> </tr> <tr> <td><b>WACS_LLCORNER</b></td> <td>U+2514</td> <td>+</td> <td>m</td> <td>lower left-hand corner</td> </tr> <tr> <td><b>WACS_LRCORNER</b></td> <td>U+2518</td> <td>+</td> <td>j</td> <td>lower right-hand corner</td> </tr> <tr> <td><b>WACS_LTEE</b></td> <td>U+2524</td> <td>+</td> <td>t</td> <td>left tee</td> </tr> <tr> <td><b>WACS_NEQUAL</b></td> <td>U+2260</td> <td>!</td> <td>|</td> <td>not-equal</td> </tr> <tr> <td><b>WACS_PI</b></td> <td>U+03c0</td> <td>*</td> <td>{</td> <td>greek pi</td> </tr> <tr> <td><b>WACS_PLMINUS</b></td> <td>U+00b1</td> <td>#</td> <td>g</td> <td>plus/minus</td> </tr> <tr> <td><b>WACS_PLUS</b></td> <td>U+253c</td> <td>+</td> <td>n</td> <td>plus</td> </tr> <tr> <td><b>WACS_RARROW</b></td> <td>U+2192</td> <td>&gt;</td> <td>+</td> <td>arrow pointing right</td> </tr> <tr> <td><b>WACS_RTEE</b></td> <td>U+251c</td> <td>+</td> <td>u</td> <td>right tee</td> </tr> <tr> <td><b>WACS_S1</b></td> <td>U+23ba</td> <td>-</td> <td>o</td> <td>scan line 1</td> </tr> <tr> <td><b>WACS_S3</b></td> <td>U+23bb</td> <td>-</td> <td>p</td> <td>scan line 3</td> </tr> <tr> <td><b>WACS_S7</b></td> <td>U+23bc</td> <td>-</td> <td>r</td> <td>scan line 7</td> </tr> <tr> <td><b>WACS_S9</b></td> <td>U+23bd</td> <td>_</td> <td>s</td> <td>scan line 9</td> </tr> <tr> <td><b>WACS_STERLING</b></td> <td>U+00a3</td> <td>f</td> <td>}</td> <td>pound-sterling symbol</td> </tr> <tr> <td><b>WACS_TTEE</b></td> <td>U+252c</td> <td>+</td> <td>w</td> <td>top tee</td> </tr> <tr> <td><b>WACS_UARROW</b></td> <td>U+2191 </td> <td>^</td> <td>-</td> <td>arrow pointing up</td> </tr> <tr> <td><b>WACS_ULCORNER</b></td> <td>U+250c</td> <td>+</td> <td>l</td> <td>upper left-hand corner</td> </tr> <tr> <td><b>WACS_URCORNER</b></td> <td>U+2510</td> <td>+</td> <td>k</td> <td>upper right-hand corner</td> </tr> <tr> <td><b>WACS_VLINE</b></td> <td>U+2502</td> <td>|</td> <td>x</td> <td>vertical line</td> </tr>
</table>
<p>The <i>ncurses</i> wide API also defines symbols for thick lines (<b>acsc</b> “J” through “N”, “T” through “X”, and “Q”):</p>

<table> <tr> <td><b></b></td> <td><b>Unicode</b></td> <td><b>ASCII</b></td> <td><b>acsc</b></td> <td><b></b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>ACS Name</b></td> <td><b>Default</b></td> <td><b>Default</b></td> <td><b>Char</b></td> <td><b>Glyph Name</b></td> </tr> <tr> <td><b>WACS_T_BTEE</b></td> <td>U+253b</td> <td>+</td> <td>V</td> <td>thick tee pointing up</td> </tr> <tr> <td><b>WACS_T_HLINE</b></td> <td>U+2501</td> <td>-</td> <td>Q</td> <td>thick horizontal line</td> </tr> <tr> <td><b>WACS_T_LLCORNER</b></td> <td>U+2517</td> <td>+</td> <td>M</td> <td>thick lower left corner</td> </tr> <tr> <td><b>WACS_T_LRCORNER</b></td> <td>U+251b</td> <td>+</td> <td>J</td> <td>thick lower right corner</td> </tr> <tr> <td><b>WACS_T_LTEE</b></td> <td>U+252b</td> <td>+</td> <td>T</td> <td>thick tee pointing right</td> </tr> <tr> <td><b>WACS_T_PLUS</b></td> <td>U+254b</td> <td>+</td> <td>N</td> <td>thick large plus</td> </tr> <tr> <td><b>WACS_T_RTEE</b></td> <td>U+2523</td> <td>+</td> <td>U</td> <td>thick tee pointing left</td> </tr> <tr> <td><b>WACS_T_TTEE</b></td> <td>U+2533</td> <td>+</td> <td>W</td> <td>thick tee pointing down</td> </tr> <tr> <td><b>WACS_T_ULCORNER</b></td> <td>U+250f</td> <td>+</td> <td>L</td> <td>thick upper left corner</td> </tr> <tr> <td><b>WACS_T_URCORNER</b></td> <td>U+2513</td> <td>+</td> <td>K</td> <td>thick upper right corner</td> </tr> <tr> <td><b>WACS_T_VLINE</b></td> <td>U+2503</td> <td>|</td> <td>X</td> <td>thick vertical line</td> </tr>
</table>
<p>and for double lines (<b>acsc</b> “A” through “I”, plus “R” and “Y”):</p>

<table> <tr> <td><b></b></td> <td><b>Unicode</b></td> <td><b>ASCII</b></td> <td><b>acsc</b></td> <td><b></b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>ACS Name</b></td> <td><b>Default</b></td> <td><b>Default</b></td> <td><b>Char</b></td> <td><b>Glyph Name</b></td> </tr> <tr> <td><b>WACS_D_BTEE</b></td> <td>U+2569</td> <td>+</td> <td>H</td> <td>double tee pointing up</td> </tr> <tr> <td><b>WACS_D_HLINE</b></td> <td>U+2550</td> <td>-</td> <td>R</td> <td>double horizontal line</td> </tr> <tr> <td><b>WACS_D_LLCORNER</b></td> <td>U+255a</td> <td>+</td> <td>D</td> <td>double lower left corner</td> </tr> <tr> <td><b>WACS_D_LRCORNER</b></td> <td>U+255d</td> <td>+</td> <td>A</td> <td>double lower right corner</td> </tr> <tr> <td><b>WACS_D_LTEE</b></td> <td>U+2560</td> <td>+</td> <td>F</td> <td>double tee pointing right</td> </tr> <tr> <td><b>WACS_D_PLUS</b></td> <td>U+256c</td> <td>+</td> <td>E</td> <td>double large plus</td> </tr> <tr> <td><b>WACS_D_RTEE</b></td> <td>U+2563</td> <td>+</td> <td>G</td> <td>double tee pointing left</td> </tr> <tr> <td><b>WACS_D_TTEE</b></td> <td>U+2566</td> <td>+</td> <td>I</td> <td>double tee pointing down</td> </tr> <tr> <td><b>WACS_D_ULCORNER</b></td> <td>U+2554</td> <td>+</td> <td>C</td> <td>double upper left corner</td> </tr> <tr> <td><b>WACS_D_URCORNER</b></td> <td>U+2557</td> <td>+</td> <td>B</td> <td>double upper right corner</td> </tr> <tr> <td><b>WACS_D_VLINE</b></td> <td>U+2551</td> <td>|</td> <td>Y</td> <td>double vertical line</td> </tr>
</table>
<p>Unicode's descriptions for these characters differs slightly from <i>ncurses</i>, by introducing the term “light” (along with less important details). Here are its descriptions for the normal, thick, and double horizontal lines:</p>
<ul> <li>U+2500 BOX DRAWINGS LIGHT HORIZONTAL</li> <li>U+2501 BOX DRAWINGS HEAVY HORIZONTAL</li> <li>U+2550 BOX DRAWINGS DOUBLE HORIZONTAL</li>
</ul> <h2>RETURN VALUE</h2>
<p>These functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer,</li> <li>wrapping to a new line is impossible because <b>scrollok</b>(3NCURSES) has not been called on <i>win</i> (or <b>stdscr</b>, as applicable) when writing to its bottom right location is attempted, or</li> <li>it is not possible to add a complete character at the cursor position.</li>
</ul>
<p>Functions prefixed with “mv” first perform cursor movement and fail if the position (<i>y</i>, <i>x</i>) is outside the window boundaries.</p> <h2>NOTES</h2>
<p><b>add_wch</b>, <b>mvadd_wch</b>, <b>mvwadd_wch</b>, and <b>echo_wchar</b> may be implemented as macros.</p> <h2>EXTENSIONS</h2>
<p>The symbols <i>WACS_S3</i>, <i>WACS_S7</i>, <i>WACS_LEQUAL</i>, <i>WACS_GEQUAL</i>, <i>WACS_PI</i>, <i>WACS_NEQUAL</i>, and <i>WACS_STERLING</i> are not standard. However, many publicly available <i>terminfo</i> entries include <b>acs_chars</b> (<b>acsc</b>) capabilities in which their key characters (<b>pryz{|}</b>) are embedded, and a second-hand list of their character descriptions has come to light. The <i>ncurses</i> developers invented WACS-prefixed names for them.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>These functions are described in X/Open Curses Issue 4. It specifies no error conditions for them.</p>
<p>The defaults specified for forms-drawing characters apply in the POSIX locale. X/Open Curses makes it clear that the WACS_ symbols should be defined as a pointer to <i>cchar_t</i> data, e.g., in the discussion of <i>border_set</i>. A few implementations are problematic:</p>
<ul> <li>NetBSD <i>curses</i> defines the symbols as a <i>wchar_t</i> within a <i>cchar_t</i>.</li> <li>HP-UX <i>curses</i> equates some of the <i>ACS_</i> symbols to the analogous <i>WACS_</i> symbols as if the <i>ACS_</i> symbols were wide characters. The misdefined symbols are the arrows and other symbols which are not used for line-drawing.</li>
</ul>
<p>X/Open Curses does not specify symbols for thick- or double-lines. SVr4 <i>curses</i> implementations defined their line-drawing symbols in terms of intermediate symbols. <i>ncurses</i> extends those symbols, providing new definitions not found in SVr4 implementations.</p>
<p>Not all Unicode-capable terminals provide support for VT100-style alternate character sets (i.e., the <i>acsc_chars</i> (<b>acsc</b>) capability), with their corresponding line-drawing characters. X/Open Curses did not address the aspect of integrating Unicode with line-drawing characters. Existing implementations of System V <i>curses</i> (AIX, HP-UX, Solaris) use only the <i>acsc_chars</i> (<b>acsc</b>) character-mapping to provide this feature. As a result, those implementations can use only single-byte line-drawing characters. <i>ncurses</i> 5.3 (2002) provided a table of Unicode values to solve these problems. NetBSD <i>curses</i> incorporated that table in 2010.</p>
<p><i>ncurses</i> uses the Unicode values instead of the terminal type description's <i>acsc_chars</i> (<b>acsc</b>) mapping as discussed in <b>ncurses</b>(3NCURSES) for the environment variable <i>NCURSES_NO_UTF8_ACS</i>. In contrast, for the same cases, the line-drawing characters described in <b>addch</b>(3NCURSES) will use only the ASCII default values.</p>
<p>Having Unicode available does not solve all of the problems with line-drawing for <i>curses</i>:</p>
<ul> <li>The closest Unicode equivalents to the VT100 graphics <i>S1</i>, <i>S3</i>, <i>S7</i>, and <i>S9</i> frequently are not displayed at the regular intervals which the terminal used.</li> <li>The <i>lantern</i> is a special case. It originated with the AT&amp;T 4410 terminal in the early 1980s. There is no accessible documentation depicting the lantern symbol on the AT&amp;T terminal.</li>
</ul>
<dl> 
 
<dd>Lacking documentation, most readers assume that a <i>storm lantern</i> was intended. But there are several possibilities, all with problems.</dd> 
 
<dd>Unicode 6.0 (2010) does provide two lantern symbols: U+1F383 and U+1F3EE. Those were not available in 2002, and are irrelevant since they lie outside the Basic Multilingual Plane and as a result are unavailable on many terminals. They are not storm lanterns, in any case.</dd> 
 
<dd>Most <i>storm lanterns</i> have a tapering glass chimney (to guard against tipping); some have a wire grid protecting the chimney.</dd> 
 
<dd>For the tapering appearance, ☃ U+2603 was adequate. In use on a terminal, no one can tell what the image represents. Unicode calls it a snowman.</dd> 
 
<dd>Others have suggested these alternatives: § U+00A7 (section mark), Θ U+0398 (theta), Φ U+03A6 (phi), δ U+03B4 (delta), ⌧ U+2327 (x in a rectangle), ╬ U+256C (forms double vertical and horizontal), and ☒ U+2612 (ballot box with x).</dd>
</dl> <h3>Complex Characters</h3>
<p>The complex character type <i>cchar_t</i> can store more than one wide character (<i>wchar_t</i>). X/Open Curses does not mention this possibility, specifying behavior only where <i>wch</i> is a single character, either spacing or non-spacing.</p>
<p><i>ncurses</i> assumes that <i>wch</i> is constructed using <b>setcchar</b>(3NCURSES), and in turn that the result</p>
<ul> <li>contains at most one spacing character at the beginning of its list of wide characters, and zero or more non-spacing characters, or</li> <li>holds one non-spacing character.</li>
</ul>
<p>In the latter case, <i>ncurses</i> adds the non-spacing character to the active complex character.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions. The System V Interface Definition (SVID) Version 4 of the same year specified functions named <i>waddwch</i> (and the usual variants), <i>echowchar</i>, and <i>wechowchar</i>. These were later additions to SVr4.<i>x</i>, not appearing in the first SVr4 (1989). They differed from X/Open's later <i>wadd_wch</i> and <i>wecho_wchar</i> in that they each took an argument of type <i>wchar_t</i> instead of <i>cchar_t</i>. SVID defined no <i> WACS_</i> symbols.</p>
<p>X/Open Curses Issue 4 also defined many of the <i>WACS_</i> constants, excepting <i>WACS_GEQUAL</i>, <i>WACS_LEQUAL</i>, <i>WACS_NEQUAL</i>, <i>WACS_PI</i>, <i>WACS_S3</i>, <i>WACS_S7</i>, and <i>WACS_STERLING</i>; and those for drawing thick and double lines.</p>
<p><i>ncurses</i> 5.3 (2002) furnished the remaining <i>WACS_</i> constants.</p> <h2>SEE ALSO</h2>
<p><b>addch</b>(3NCURSES) describes comparable functions of the <i>ncurses</i> library in its non-wide-character configuration.</p>
<p><b>ncurses</b>(3NCURSES), <b>addwstr</b>(3NCURSES), <b>add_wchstr</b>(3NCURSES), <b>attr</b>(3NCURSES), <b>bkgrnd</b>(3NCURSES), <b>clear</b>(3NCURSES), <b>getcchar</b>(3NCURSES), <b>outopts</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b><a href="/docs/linux/man/3-putwc/">putwc</a></b>(3)</p>

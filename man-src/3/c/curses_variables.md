---
title: "curses_variables(3)"
name: "curses_variables"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses_variables/"
description: "bool, chtype, cchar_t, attr_t, SCREEN, WINDOW, TRUE, FALSE, ERR, OK, CCHARW_MAX, curscr, newscr, stdscr, COLORS, COLOR_PAIRS, COLS, LINES, ESCDELAY, TABSIZE – curses data types, constants, and global variables"
---

<p><i>bool</i>, <i>chtype</i>, <i>cchar_t</i>, <i>attr_t</i>, <i>SCREEN</i>, <i>WINDOW</i>, <b>TRUE</b>, <b>FALSE</b>, <b>ERR</b>, <b>OK</b>, <b>CCHARW_MAX</b>, <b>curscr</b>, <b>newscr</b>, <b>stdscr</b>, <b>COLORS</b>, <b>COLOR_PAIRS</b>, <b>COLS</b>, <b>LINES</b>, <b>ESCDELAY</b>, <b>TABSIZE</b> - <i>curses</i> data types, constants, and global variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
/* data types */
typedef /* ... */ bool;
typedef /* ... */ chtype;
typedef /* ... */ cchar_t;
typedef /* ... */ attr_t;
typedef /* ... */ SCREEN;
typedef /* ... */ WINDOW;
/* constants */
const bool TRUE;
const bool FALSE;
const /* ... */ ERR;
const /* ... */ OK;
/* extension */
const /* ... */ CCHARW_MAX;
/* variables */
int COLORS;
int COLOR_PAIRS;
int COLS;
int LINES;
WINDOW * curscr;
WINDOW * stdscr;
/* extensions */
int ESCDELAY;
int TABSIZE;
WINDOW * newscr;</code></pre><h2>DESCRIPTION</h2>
<p>This page summarizes data types, constants, and variables provided by the <i>curses</i> library. Locate further discussion in <b>ncurses</b>(3NCURSES).</p>
<p>Depending on <i>ncurses</i>'s build-time configuration, the variables may instead be macros (see <b>threads</b>(3NCURSES) and <b>opaque</b>(3NCURSES)) that provide read-only access to the library's state. In either case, applications should treat them as read-only to avoid confusing the library.</p> <h2>CONSTANTS</h2> <h3>TRUE, FALSE</h3>
<p>The <i>curses</i> library defines <b>TRUE</b> and <b>FALSE</b> to represent the values of the Boolean data type.</p> <h3>ERR, OK</h3>
<p><i>curses</i> and <i>terminfo</i> functions frequently return these constant integral values indicating failure and success, respectively.</p> <h3>CCHARW_MAX</h3>
<p>This integral value, an <i>ncurses</i> extension, indicates the maximum number of <i>wchar_t</i> wide characters that can be stored in a <i>curses</i> complex character <i>cchar_t</i>.</p> <h2>DATA TYPES</h2> <h3><i>bool</i></h3>
<p><i>curses</i> defines an integral type <i>bool</i>. X/Open Issue 4 <i>curses</i> (1996) preceded the ISO C99 and ISO C++98 standards, each of which also defined a Boolean data type of the same name.</p>
<p><i>ncurses</i>'s configure script attempts to discover the data type used by the system's C and C++ compilers, to reuse them as its own <i>bool</i>.</p> <h3><i>chtype</i></h3>
<p>The <i>chtype</i> integral type combines a (“narrow”, 8-bit) character with attributes encoding the character's <i>rendition</i>, such as the styling of its typeface and/or foreground and background colors. See, for example, <b>addch</b>(3NCURSES), <b>attron</b>(3NCURSES), and <b>inch</b>(3NCURSES).</p> <h3><i>cchar_t</i>, <i>attr_t</i></h3>
<p><i>chtype</i> is too small for the standard C library's wide-character type, <i>wchar_t</i>. <i>cchar_t</i> is a type that can accommodate an <i>attr_t</i> and enough wide characters to store what Unicode terms a <i>grapheme cluster</i> (a “user-perceived character” [UAX #29], which may nevertheless require several character encoding units to represent). <i>attr_t</i> is an integral type storing “wide” attributes that apply to <i>cchar_t</i>s. See, for example, <b>add_wch</b>(3NCURSES), <b>attr_on</b>(3NCURSES), and <b>in_wch</b>(3NCURSES).</p> <h3><i>SCREEN</i></h3>
<p><i>curses</i> manages a terminal device with this structure type; see <b>initscr</b>(3NCURSES).</p> <h3><i>WINDOW</i></h3>
<p><i>curses</i> represents rectangular portions of the terminal screen with the <i>WINDOW</i> structure type; see subsection “Overview” of <b>ncurses</b>(3NCURSES).</p> <h2>VARIABLES</h2> <h3>curscr, newscr, stdscr</h3>
<p>When a <i>curses</i> application calls <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES), the library creates a window named <b>stdscr</b> that is the same size as the terminal screen, (minus any lines reserved by <b>ripoffline</b>(3NCURSES) or <b>slk_init</b>(3NCURSES)) and is the implicit window used by functions that interact with a window but do not take a parameter identifying one; many <i>curses</i> functions use it. An application need not use <b>stdscr</b>; it might prefer to tile the display into multiple windows instead.</p>
<p>The library records updates to the terminal screen in a window named <b>curscr</b>. This object is referred to as the “physical screen” in <b>refresh</b>(3NCURSES) and <b>outopts</b>(3NCURSES).</p>
<p><i>ncurses</i> collects pending updates to the terminal screen in a window named <b>newscr</b>. This object is referred to as the “virtual screen” in the <b>kernel</b>(3NCURSES), <b>refresh</b>(3NCURSES), and <b>outopts</b>(3NCURSES). When the screen is refreshed, <i>curses</i> determines a minimal set of updates using the terminal's capabilities to make <b>curscr</b> look like <b>newscr</b>.</p> <h3>COLORS</h3>
<p>Once a <i>curses</i> screen is initialized, <b>COLORS</b> contains the number of colors supported by the terminal; see <b>color</b>(3NCURSES).</p> <h3>COLOR_PAIRS</h3>
<p>Once a <i>curses</i> screen is initialized, <b>COLOR_PAIRS</b> contains the number of color pairs supported by the terminal; see <b>color</b>(3NCURSES).</p> <h3>COLS, LINES</h3>
<p>Once a <i>curses</i> screen is initialized, <b>COLS</b> and <b>LINES</b> contain its width and height in character cells, respectively; that is, the number of columns and lines.</p> <h3>ESCDELAY</h3>
<p>When reading key strokes from a window in keypad mode, <i>curses</i> distinguishes the ESC character resulting from a user's press of the “Escape” key on the input device from one beginning an escape sequence (commonly produced by function keys), by waiting after receiving the escape character to see if further characters are available on the input stream within a short interval. <b>ESCDELAY</b> stores this interval in milliseconds.</p>
<p>If <b>keypad</b>(3NCURSES) is disabled for the <i>curses</i> window receiving input, a program must disambiguate escape sequences itself.</p> <h3>TABSIZE</h3>
<p>The <i>curses</i> library converts a tab character to this number of spaces as it adds a tab to a window; see <b>addch</b>(3NCURSES).</p> <h2>NOTES</h2>
<p>Initialize a <i>curses</i> screen with either <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES).</p>
<p>If <i>ncurses</i> is configured to provide separate <i>curses</i> and <i>tinfo</i> libraries, most of these symbols reside in the former. Both use the <b>bool</b> data type.</p> <h2>EXTENSIONS</h2>
<p>The <b>CCHARW_MAX</b> constant, and <b>ESCDELAY</b>, <b>TABSIZE</b>, and <b>newscr</b> variables, are extensions, the first of these originating in <i>ncurses</i>.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>The X/Open Curses standard documents all of the foregoing types and symbols except for <b>CCHARW_MAX</b>, <b>newscr</b>, <b>TABSIZE</b>, and <b>ESCDELAY</b>.</p>
<p>X/Open Curses describes <b>curscr</b> only as “an internal data structure”; SVr4 gave more details, noting its use “for certain low-level operations like clearing and redrawing a screen containing garbage”. Neither specified its interaction with the rest of the interface beyond use as an argument to <b>clearok</b>(3NCURSES) and <b>wrefresh</b>(3NCURSES).</p>
<p><b>newscr</b> is a feature of SVr4 <i>curses</i>. When refreshing the screen, it is used as a working area for combining the standard window <b>stdscr</b> with any others the application may have created with <b>newwin</b>(3NCURSES). When the update of <b>newscr</b> is complete, <i>curses</i> modifies <b>curscr</b> to match <b>newscr</b>.</p>
<p><b>TABSIZE</b> is a feature of SVr4 <i>curses</i>.</p>
<ul> <li>SVr4 initially sets <b>TABSIZE</b> from the terminal description's <b>init_tabs</b> (<b>it</b>) capability. After that, it can be altered by applications using SVr4 <i>curses</i>.</li> <li>SVr4 <i>curses</i> uses <b>TABSIZE</b>'s value to compute the position of tab stops when updating both the virtual screen with <b>addch</b>(3NCURSES) and the physical screen with <b>mvcur</b>(3NCURSES).</li> <li>In <i>ncurses</i>, <b>TABSIZE</b>'s value affects only the virtual screen. The library uses the terminal type description's <b>init_tabs</b> (<b>it</b>) capability to compute hardware tabs (that is, tab stops on the physical screen).</li> <li>Other implementations differ. For instance, NetBSD <i>curses</i> allows <b>TABSIZE</b> to be set through an environment variable. <i>ncurses</i> does not.</li>
</ul>
<dl> 
 
<dd>NetBSD <i>curses</i> does not support hardware tabs; it uses the <b>init_tabs</b> (<b>it</b>) capability and the <b>TABSIZE</b> variable only to update the virtual screen.</dd>
</dl>
<p><b>ESCDELAY</b> is a feature of AIX <i>curses</i>.</p>
<ul> <li>AIX treats <b>ESCDELAY</b>'s value as counting <i>fifths</i> of milliseconds.</li> <li>AIX's default <b>ESCDELAY</b> equals 0.1 seconds.</li> <li>AIX also enforces a limit of 10,000 seconds for <b>ESCDELAY</b>; <i>ncurses</i> does not enforce an upper limit.</li>
</ul>
<p><i>ncurses</i> has long interpreted <b>ESCDELAY</b> as a count of milliseconds, making it impossible to be completely compatible with AIX. Consequently, most users have decided either to override the value, or to rely upon its default.</p> <h2>SEE ALSO</h2>
<p><a href="https://unicode.org/reports/tr29/">[UAX #29] “Unicode Standard Annex #29: Unicode Text Segmentation”</a></p>
<p><b>getcchar</b>(3NCURSES) further discusses the <i>ncurses</i> extension <b>CCHARW_MAX</b>.</p>
<p><b>ncurses</b>(3NCURSES), <b>color</b>(3NCURSES), <b>opaque</b>(3NCURSES), <b>terminfo</b>(3NCURSES), <b>threads</b>(3NCURSES), <b>terminfo_variables</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

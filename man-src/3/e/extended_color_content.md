---
title: "extended_color_content(3)"
name: "extended_color_content"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extended_color_content/"
description: "start_color, has_colors, can_change_color, init_pair, init_color, init_extended_pair, init_extended_color, color_content, pair_content, extended_color_content, extended_pair_content, reset_color_pairs, COLOR_PAIR, PAIR_NUMBER, COLORS, COLOR_PAIRS, COLOR_BLACK, COLOR_RED, COLOR_GREEN, COLOR_YELLOW, COLOR_BLUE, COLOR_MAGENTA, COLOR_CYAN, COLOR_WHITE, A_COLOR – manipulate terminal colors with curses"
---

<p><b>start_color</b>, <b>has_colors</b>, <b>can_change_color</b>, <b>init_pair</b>, <b>init_color</b>, <b>init_extended_pair</b>, <b>init_extended_color</b>, <b>color_content</b>, <b>pair_content</b>, <b>extended_color_content</b>, <b>extended_pair_content</b>, <b>reset_color_pairs</b>, <b>COLOR_PAIR</b>, <b>PAIR_NUMBER</b>, <b>COLORS</b>, <b>COLOR_PAIRS</b>, <b>COLOR_BLACK</b>, <b>COLOR_RED</b>, <b>COLOR_GREEN</b>, <b>COLOR_YELLOW</b>, <b>COLOR_BLUE</b>, <b>COLOR_MAGENTA</b>, <b>COLOR_CYAN</b>, <b>COLOR_WHITE</b>, <b>A_COLOR</b> - manipulate terminal colors with <i>curses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
/* variables */
int COLOR_PAIRS;
int COLORS;
int start_color(void);
bool has_colors(void);
bool can_change_color(void);
int init_pair(short pair, short f, short b);
int init_color(short color, short r, short g, short b);
/* extensions */
int init_extended_pair(int pair, int f, int b);
int init_extended_color(int color, int r, int g, int b);
int color_content(short color, short *r, short *g, short *b);
int pair_content(short pair, short *f, short *b);
/* extensions */
int extended_color_content(int color, int *r, int *g, int *b);
int extended_pair_content(int pair, int *f, int *b);
/* extension */
void reset_color_pairs(void);
/* macros */
int COLOR_PAIR(int n);
PAIR_NUMBER(int attr);
COLOR_BLACK
COLOR_RED
COLOR_GREEN
COLOR_YELLOW
COLOR_BLUE
COLOR_MAGENTA
COLOR_CYAN
COLOR_WHITE
A_COLOR</code></pre><h2>DESCRIPTION</h2> <h3>Overview</h3>
<p><i>curses</i> supports color attributes on terminals with that capability. Call <b>start_color</b> (typically right after <b>initscr</b>(3NCURSES)) to enable this feature. Colors are always used in pairs. A <i>color pair</i> couples a foreground color for characters with a background color for the blank field on which characters are rendered. <b>init_pair</b> initializes a color pair. The macro <b>COLOR_PAIR</b>(<i>n</i>) can then convert the pair to a video attribute.</p>
<p>If a terminal has the relevant capability, <b>init_color</b> permits (re)definition of a color. <b>has_colors</b> and <b>can_change_color</b> return <b>TRUE</b> or <b>FALSE</b>, depending on whether the terminal has color capability and whether the programmer can change the colors. <b>color_content</b> permits extraction of the red, green, and blue components of an initialized color. <b>pair_content</b> permits discovery of a color pair's current definition.</p> <h3>Rendering</h3>
<p><i>curses</i> combines the following data to render a character cell. Any of them can include color information.</p>
<ul> <li><i>curses</i> character attributes, as from <b>waddch</b>(3NCURSES) or <b>wadd_wch</b>(3NCURSES)</li> <li>window attributes, as from <b>wattrset</b>(3NCURSES) or <b>wattr_set</b>(3NCURSES)</li> <li>window background character attributes, as from <b>wbkgdset</b>(3NCURSES) or <b>wbkgrndset</b>(3NCURSES)</li>
</ul>
<p>Per-character and window attributes are usually set through a function parameter containing attributes including a color pair value. Some functions, such as <b>wattr_set</b>, use a separate color pair number parameter.</p>
<p>The background character is a special case: it includes a character code, just as if it were passed to <b>waddch</b>.</p>
<p>The <i>curses</i> library does the actual work of combining these color pairs in an internal function called from <b>waddch</b>:</p>
<dl> 
<dt>•</dt> 
<dd>If the parameter passed to <b>waddch</b> is <i>blank</i>, and it uses the special color pair 0, <i>curses</i> next checks the window attribute.</dd>
</dl> <ul> <li>If the window attribute does not use color pair 0, <i>curses</i> uses the color pair from the window attribute.</li> <li>Otherwise, <i>curses</i> uses the background character.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>If the parameter passed to <b>waddch</b> is <i>not blank</i>, or it does not use the special color pair 0, <i>curses</i> prefers the color pair from the parameter, if it is nonzero. Otherwise, it tries the window attribute next, and finally the background character.</dd>
</dl>
<p>Some <i>curses</i> functions such as <b>wprintw</b> call <b>waddch</b>. Those do not combine its parameter with a color pair. Consequently those calls use only the window attribute or the background character.</p> <h2>CONSTANTS</h2>
<p>ISO 6429 and ECMA-48 define eight standard colors (also known as “ANSI” colors). <i>curses.h</i> defines object-like macros <b>COLOR_BLACK</b>, <b>COLOR_RED</b>, <b>COLOR_GREEN</b>, <b>COLOR_YELLOW</b>, <b>COLOR_BLUE</b>, <b>COLOR_MAGENTA</b>, <b>COLOR_CYAN</b>, and <b>COLOR_WHITE</b> accordingly. <i>curses</i> assumes that <b>COLOR_BLACK</b> is the default background color for all terminals. <i>ncurses</i> offers an extension to override that assumption; see <b>assume_default_colors</b>(3NCURSES). Some terminals support additional colors that lack standard names.</p>
<p><b>A_COLOR</b> is a bit mask that, when bitwise “and”-ed with a <i>chtype</i>, extracts its color pair identifier.</p> <h2>VARIABLES</h2> <h3>COLORS</h3>
<p>is initialized by <b>start_color</b> to the maximum number of colors the terminal can support.</p> <h3>COLOR_PAIRS</h3>
<p>is initialized by <b>start_color</b> to the maximum number of color pairs the terminal can support. Often, its value is the product <b>COLORS</b> × <b>COLORS</b>, but this is not always true.</p>
<ul> <li>A few terminals use the HLS color space (see <b>start_color</b> below), ignoring this rule; and</li> <li>terminals supporting a large number of colors are limited to the number of color pairs that a <i>signed short</i> value can represent.</li>
</ul> <h2>FUNCTIONS</h2> <h3>start_color</h3>
<p>The <b>start_color</b> routine requires no arguments. It must be called if the programmer wants to use colors, and before any other color manipulation routine is called. It is good practice to call this routine right after <b>initscr</b>. <b>start_color</b> does this:</p>
<ul> <li>It initializes two global variables, <b>COLORS</b> and <b>COLOR_PAIRS</b> (respectively defining the maximum number of colors and color pairs the terminal can support).</li> <li>It initializes the special color pair <b>0</b> to the default foreground and background colors. No other color pairs are initialized.</li> <li>It restores the colors on the terminal to the values they had when the terminal was just turned on.</li> <li>If the terminal supports the <b>initc</b> (<b>initialize_color</b>) capability, <b>start_color</b> initializes its internal table representing the red, green, and blue components of the color palette.</li>
</ul>
<dl> 
 
<dd>The components depend on whether the terminal uses CGA (aka “ANSI”) or HLS (i.e., the <b>hls</b> (<b>hue_lightness_saturation</b>) capability is set). The table is initialized first for eight basic colors (black, red, green, yellow, blue, magenta, cyan, and white), using weights that depend upon the CGA/HLS choice. For “ANSI” colors the weights are <b>680</b> or <b>0</b> depending on whether the corresponding red, green, or blue component is used or not. That permits using <b>1000</b> to represent bold/bright colors. After the initial eight colors (if the terminal supports more than eight colors) the components are initialized using the same pattern, but with weights of <b>1000</b>. SVr4 uses a similar scheme, but uses <b>1000</b> for the components of the initial eight colors.</dd> 
 
<dd><b>start_color</b> does not attempt to set the terminal's color palette to match its built-in table. An application may use <b>init_color</b> to alter the internal table along with the terminal's color.</dd>
</dl>
<p>These limits apply to color values and color pairs. Values outside these limits are not valid, and may result in a runtime error:</p>
<ul> <li><b>COLORS</b> corresponds to the terminal database's <b>max_colors</b> capability, (see <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)).</li> <li>color values are expected to be in the range <b>0</b> to <b>COLORS-1</b>, inclusive (including <b>0</b> and <b>COLORS-1</b>).</li> <li>a special color value <b>-1</b> is used in certain extended functions to denote the <i>default color</i> (see <b>use_default_colors</b>(3NCURSES)).</li> <li><b>COLOR_PAIRS</b> corresponds to the terminal database's <b>max_pairs</b> capability, (see <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)).</li> <li>valid color pair values are in the range <b>1</b> to <b>COLOR_PAIRS-1</b>, inclusive.</li> <li>color pair <b>0</b> is special; it denotes “no color”.</li>
</ul>
<dl> 
 
<dd>Color pair <b>0</b> is assumed to be white on black, but is actually whatever the terminal implements before color is initialized. It cannot be modified by the application.</dd>
</dl> <h3>has_colors</h3>
<p><b>has_colors</b> returns <b>TRUE</b> if the terminal supports colors and <b>FALSE</b> if it does not. <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES) must be called first, but <b>start_color</b> need not be. An application might call <b>has_colors</b> to decide whether to use color or a video attribute like <b>A_BOLD</b> to render text.</p>
<p>Color support in <i>curses</i> requires that the terminal type description support the capabilities <b>max_colors</b> (<b>colors</b>), <b>max_pairs</b> (<b>pairs</b>), and any of</p>
<ul> <li><b>set_foreground</b> (<b>setf</b>) and <b>set_background</b> (<b>setb</b>);</li> <li><b>set_a_foreground</b> (<b>setaf</b>) and <b>set_a_background</b> (<b>setab</b>); or</li> <li><b>set_color_pair</b> (<b>scp</b>).</li>
</ul> <h3>can_change_color</h3>
<p>The <b>can_change_color</b> routine requires no arguments. It returns <b>TRUE</b> if the terminal supports colors and can change their definitions; other, it returns <b>FALSE</b>. This routine facilitates writing terminal-independent programs.</p> <h3>init_pair</h3>
<p>The <b>init_pair</b> routine changes the definition of a color pair. It takes three arguments: the number of the color pair to be changed, the foreground color number, and the background color number. For portable applications:</p>
<ul> <li>The first argument must be a valid color pair value. If default colors are used (see <b>use_default_colors</b>(3NCURSES)) the upper limit is adjusted to allow for extra pairs which use a default color in foreground and/or background.</li> <li>The second and third arguments must be valid color values.</li>
</ul>
<p>If the color pair was previously initialized, the screen is refreshed and all occurrences of that color pair are changed to the new definition.</p>
<p>As an extension, <i>ncurses</i> allows you to set color pair <b>0</b> via the <b>assume_default_colors</b>(3NCURSES) routine, or to specify the use of default colors (color number <b>-1</b>) if you first invoke the <b>use_default_colors</b>(3NCURSES) routine.</p> <h3>init_extended_pair</h3>
<p>Because <b>init_pair</b> uses signed <b>short</b>s for its parameters, that limits color pairs and color-values to 32767 on modern hardware. The extension <b>init_extended_pair</b> uses <b>int</b>s for the color pair and color-value, allowing a larger number of colors to be supported.</p> <h3>init_color</h3>
<p>The <b>init_color</b> routine changes the definition of a color. It takes four arguments: the number of the color to be changed followed by three RGB values (for the amounts of red, green, and blue components).</p>
<ul> <li>The first argument must be a valid color value; default colors are not allowed here. (See the section <b>Colors</b> for the default color index.)</li> <li>Each of the last three arguments must be a value in the range <b>0</b> through <b>1000</b>.</li>
</ul>
<p>When <b>init_color</b> is used, all occurrences of that color on the screen immediately change to the new definition.</p> <h3>init_extended_color</h3>
<p>Because <b>init_color</b> uses signed <b>short</b>s for its parameters, that limits color-values and their red, green, and blue components to 32767 on modern hardware. The extension <b>init_extended_color</b> uses <b>int</b>s for the color value and for setting the red, green, and blue components, allowing a larger number of colors to be supported.</p> <h3>color_content</h3>
<p>The <b>color_content</b> routine gives programmers a way to find the intensity of the red, green, and blue (RGB) components in a color. It requires four arguments: the color number, and three addresses of <b>short</b>s for storing the information about the amounts of red, green, and blue components in the given color.</p>
<ul> <li>The first argument must be a valid color value, i.e., <b>0</b> through <b>COLORS-1</b>, inclusive.</li> <li>The values that are stored at the addresses pointed to by the last three arguments are in the range <b>0</b> (no component) through <b>1000</b> (maximum amount of component), inclusive.</li>
</ul> <h3>extended_color_content</h3>
<p>Because <b>color_content</b> uses signed <b>short</b>s for its parameters, that limits color-values and their red, green, and blue components to 32767 on modern hardware. The extension <b>extended_color_content</b> uses <b>int</b>s for the color value and for returning the red, green, and blue components, allowing a larger number of colors to be supported.</p> <h3>pair_content</h3>
<p>The <b>pair_content</b> routine allows programmers to find out what colors a given color pair consists of. It requires three arguments: the color pair number, and two addresses of <b>short</b>s for storing the foreground and the background color numbers.</p>
<ul> <li>The first argument must be a valid color value, i.e., in the range <b>1</b> through <b>COLOR_PAIRS-1</b>, inclusive.</li> <li>The values that are stored at the addresses pointed to by the second and third arguments are in the range <b>0</b> through <b>COLORS</b>, inclusive.</li>
</ul> <h3>extended_pair_content</h3>
<p>Because <b>pair_content</b> uses signed <b>short</b>s for its parameters, that limits color pair and color-values to 32767 on modern hardware. The extension <b>extended_pair_content</b> uses <b>int</b>s for the color pair and for returning the foreground and background colors, allowing a larger number of colors to be supported.</p> <h3>reset_color_pairs</h3>
<p>The extension <b>reset_color_pairs</b> tells <i>ncurses</i> to discard all of the color pair information which was set with <b>init_pair</b>. It also touches the current- and standard-screens, allowing an application to switch color palettes rapidly.</p> <h3>COLOR_PAIR</h3>
<p><b>COLOR_PAIR(</b><i>n</i><b>)</b> converts a color pair number to an attribute. Attributes can hold color pairs in the range 0 to 255. If you need a color pair larger than that, you must use functions such as <b>attr_set</b> (which pass the color pair as a separate parameter) rather than the legacy functions such as <b>attrset</b>.</p> <h3>PAIR_NUMBER</h3>
<p><b>PAIR_NUMBER(</b><i>attr</i>) extracts the color information from its <i>attr</i> parameter and returns it as a color pair number; it is the inverse operation of <b>COLOR_PAIR</b>.</p> <h2>RETURN VALUE</h2>
<p><b>can_change_color</b> and <b>has_colors</b> return <b>TRUE</b> or <b>FALSE</b>. The other functions return <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, functions returning an <i>int</i> recognize several error conditions.</p>
<ul> <li>All return <b>ERR</b> if the screen has not been initialized; see <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES).</li> <li>All except <b>start_color</b> return <b>ERR</b> if <b>start_color</b> has not been called, or itself returned <b>ERR</b>.</li> <li><b>start_color</b> returns <b>ERR</b> if it cannot allocate memory for its color pair table.</li> <li><b>init_color</b> returns <b>ERR</b> if the terminal type does not support assignable color values; that is, if the <b>initialize_color</b> (<b>initc</b>) capability is absent from its description.</li> <li><b>init_color</b> returns <b>ERR</b> if any of its <i>r</i>, <i>g</i>, <i>b</i> arguments is outside the range 0-1000 inclusive.</li> <li><b>init_pair</b>, <b>init_color</b>, <b>init_extended_pair</b>, <b>init_extended_color</b>, <b>color_content</b>, <b>pair_content</b>, <b>extended_color_content</b>, and <b>extended_pair_content</b> return <b>ERR</b> on attempts to use</li>
</ul> <ul> <li>color identifiers outside the range 0-<b>COLORS</b>-1 inclusive, the default colors extension notwithstanding, or</li> <li>color pair identifiers outside the range 0-<b>COLOR_PAIRS</b>-1 inclusive.</li>
</ul> <h2>NOTES</h2>
<p>In <i>ncurses</i>, <b>init_pair</b> accepts negative foreground and background color arguments to support its <b>use_default_colors</b>(3NCURSES) extension, but only after the latter function has been called.</p>
<p>The assumption that <b>COLOR_BLACK</b> is the terminal's default background color can be overridden using <i>ncurses</i>'s <b>assume_default_colors</b>(3NCURSES) extension.</p>
<p>In <i>ncurses</i>, each pointer passed to <b>color_content</b> and <b>pair_content</b> can be null, in which case the library ignores it, permitting the application to disregard unnecessary information.</p>
<p>In <i>ncurses</i>, each screen has a color activation flag, color palette, color pair table, and associated <b>COLORS</b> and <b>COLOR_PAIRS</b> values; <b>start_color</b> affects only the current screen. The SVr4 and X/Open Curses interface was not really designed with this in mind; historical implementations may use a single shared color palette.</p>
<p>Setting an implicit background color via a color pair affects only character cells that a character write operation explicitly touches. To change the background color used when parts of a window are blanked by erasing or scrolling operations, see <b>bkgd</b>(3NCURSES).</p>
<p>Several caveats apply to IBM PC-compatible machines of the 80486 era and earlier with CGA/EGA/VGA video.</p>
<ul> <li><b>COLOR_YELLOW</b> was frequently converted, in the analog domain, to a shade of brown if the intensity bit was not set. To get yellow on such devices, one would combine <b>COLOR_YELLOW</b> with the <b>A_BOLD</b> attribute.</li> <li>The <b>A_BLINK</b> attribute should in theory make the background bright. This often fails to work, and even VGA controllers for which it mostly works, such as those from Paradise and compatibles, do the wrong thing when you try to set a bright “yellow” background — you get a blinking yellow foreground instead.</li> <li>Color RGB values are not configurable on these devices (in text mode).</li>
</ul> <h2>EXTENSIONS</h2>
<p>The functions marked as extensions originated in <i>ncurses</i>, and are not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p><i>ncurses</i> satisfies X/Open Curses's minimum maximums for <i>COLORS</i> and <i>COLOR_PAIRS</i>.</p>
<p>X/Open Curses does not specify a limit for the number of colors and color pairs which a terminal can support. However, in its use of <i>short</i> for the parameters, it carries over SVr4's implementation detail for the compiled <i>terminfo</i> database, which uses signed 16-bit numbers. <i>ncurses</i> provides extended versions of the functions using <i>short</i> parameters, allowing applications to use larger color and pair identifiers.</p>
<p>SVr4 <i>curses</i> returns <i>ERR</i> from <i>pair_content</i> if its <i>pair</i> argument was not initialized using <i>init_pairs</i>, and from <i>color_content</i> if the terminal does not support changing colors. <i>ncurses</i> does neither.</p> <h2>HISTORY</h2>
<p>SVr3.2 (1987) introduced color support to <i>curses</i> with all of the symbols in the synopsis above except those marked as extensions. It reserved color pair 0 as the terminal's initial, “uncolored” state, and limited the number of possible color pairs to 64, because the color pair datum was encoded in six bits of a <i>chtype</i>.</p>
<p>SVr4 made only internal changes, such as moving the storage of color state from the <i>SCREEN</i> structure (pointed to by <i>SP</i>) to the <i>TERMINAL</i> structure (pointed to by <i>cur_term</i>).</p>
<p>Other <i>curses</i> implementations impose different limits on the number of colors and color pairs.</p>
<ul> <li><i>PCCurses</i> (1987-1990) provided for only 8 colors (and therefore required at most 8×8 = 64 color pairs).</li> <li><i>PDCurses</i> (1992-present) inherited the 8-color limitation from <i>PCCurses</i>, but changed this to 256 in version 2.5 (2001), and widened its <i>chtype</i> from 16 to 32 bits.</li> <li>X/Open Curses (1992-present) specified a new structure type, <i>cchar_t</i>, to store the character code, attribute flags, and color pair identifier, allowing an increased range of color pairs. It specifies a <i>short</i> as storing identifiers for colors and color pairs, limiting portable values to 15 bits; negative values are invalid in System V.</li> <li><i>ncurses</i> (1992-present), in its non-wide-character configuration, uses 8 bits of <i>chtype</i> for the color pair identifier.</li>
</ul>
<dl> 
 
<dd>Version 5.3 (2002) offered a wide-character interface, but encoded the color pair identifier with attributes in the character type.</dd> 
 
<dd>Since version 6 (2015), <i>ncurses</i> uses a separate <i>int</i> for the color pair identifier in a <i>cchar_t</i>, introducing extension functions to manage the wider type. When a color pair value fits in 8 bits, <i>ncurses</i> permits color pair data to be manipulated via the functions taking <i>chtype</i> arguments, even when a <i>curses</i> window uses wide-character cells.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>NetBSD <i>curses</i> used 6 bits for the color pair identifier from 2000 (when it first added color support) until 2004. At that point, NetBSD widened the color pair identifier to use 9 bits. As of 2025, that size is unchanged. Like <i>ncurses</i> before version 6, the NetBSD color pair datum is stored in the attributes field of <i>cchar_t</i>, limiting the number of color pairs.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>attr</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>default_colors</b>(3NCURSES)</p>

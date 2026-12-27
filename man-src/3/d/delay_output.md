---
title: "delay_output(3)"
name: "delay_output"
section: "3"
letter: "d"
url: "/docs/linux/man/3-delay_output/"
description: "delay_output, filter, flushinp, getwin, key_name, keyname, nofilter, putwin, unctrl, use_env, use_tioctl, wunctrl – miscellaneous curses utility routines"
---

<p><b>delay_output</b>, <b>filter</b>, <b>flushinp</b>, <b>getwin</b>, <b>key_name</b>, <b>keyname</b>, <b>nofilter</b>, <b>putwin</b>, <b>unctrl</b>, <b>use_env</b>, <b>use_tioctl</b>, <b>wunctrl</b> - miscellaneous <i>curses</i> utility routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
const char * unctrl(chtype ch);
wchar_t * wunctrl(cchar_t * wch);
const char * keyname(int c);
const char * key_name(wchar_t wc);
void filter(void);
/* extension */
void nofilter(void);
void use_env(bool bf);
/* extension */
void use_tioctl(bool bf);
int putwin(WINDOW * win, FILE * filep);
WINDOW * getwin(FILE * filep);
int delay_output(int ms);
int flushinp(void);</code></pre><h2>DESCRIPTION</h2> <h3>unctrl, wunctrl</h3>
<p><b>unctrl</b> returns a null-terminated character string printably representing the <i>curses</i> character <i>ch</i>, often one that originated in keyboard input; see <b>getch</b>(3NCURSES).</p>
<ul> <li>Printable characters represent themselves as a one-character string.</li> <li>Control characters are expressed in <b>^</b><i>X</i> notation, where <i>X</i> is the printable symbol of the control code's value plus 32 in the ISO 646/“ASCII” character set.</li> <li>DEL (character code 127) is represented as <b>^?</b>.</li> <li>A character code greater than 127 is represented in one of two ways.</li>
</ul>
<dl> 
 
<dd>If the screen has not been initialized or is in meta mode (see <b>meta</b>(3NCURSES)), it is expressed in <b>M-</b><i>X</i> notation, where X is the representation of the code's value minus 128, as described above.</dd> 
 
<dd>If the screen is not in meta mode, the character code is assumed to represent itself. It nevertheless may not be printable; this is the case for character codes 128-159 in ISO 8859 encodings.</dd> 
 
<dd><i>ncurses</i>'s <b>use_legacy_coding</b>(3NCURSES) function configures <b>unctrl</b>'s handling of these character codes.</dd>
</dl>
<p><b>wunctrl</b> returns a null-terminated wide-character string printably representing the <i>curses</i> complex character <i>wch</i>.</p>
<p>Both functions ignore the attributes and color pair selection of their argument.</p> <h3>keyname, key_name</h3>
<p>The <b>keyname</b> routine returns a character string corresponding to the key <i>c</i>. Key codes are different from character codes.</p>
<ul> <li>Key codes below 256 are characters. They are displayed using <b>unctrl</b>.</li> <li>Values above 256 may be the codes for function keys. The function key name is displayed.</li> <li>Otherwise (if there is no corresponding name and the key is not a character) the function returns null, to denote an error. X/Open also lists an “UNKNOWN KEY” return value, which some implementations return rather than null.</li>
</ul>
<p>The corresponding <b>key_name</b> returns a multibyte character string corresponding to the wide-character value <i>wc</i>. The two functions (<b>keyname</b> and <b>key_name</b>) do not return the same set of strings:</p>
<ul> <li><b>keyname</b> returns null where <b>key_name</b> would display a meta character.</li> <li><b>key_name</b> does not return the name of a function key.</li>
</ul> <h3>filter, nofilter</h3>
<p>The <b>filter</b> routine, if used, must be called before <b>initscr</b> or <b>newterm</b> are called. Calling <b>filter</b> causes these changes in initialization:</p>
<ul> <li><b>LINES</b> is set to 1;</li> <li>the capabilities <b>clear</b>, <b>cud1</b>, <b>cud</b>, <b>cup</b>, <b>cuu1</b>, <b>cuu</b>, <b>vpa</b> are disabled;</li> <li>the capability <b>ed</b> is disabled if <b>bce</b> is set;</li> <li>and the <b>home</b> string is set to the value of <b>cr</b>.</li>
</ul>
<p>The <b>nofilter</b> routine cancels the effect of a preceding <b>filter</b> call. That allows the caller to initialize a screen on a different device, using a different value of <b>$TERM</b>. The limitation arises because the <b>filter</b> routine modifies the in-memory copy of the terminal information.</p> <h3>use_env</h3>
<p>The <b>use_env</b> routine, if used, should be called before <b>initscr</b> or <b>newterm</b> are called (because those compute the screen size). It modifies the way <i>ncurses</i> treats environment variables when determining the screen size.</p>
<dl> 
<dt>•</dt> 
<dd>Normally <i>ncurses</i> looks first at the terminal database for the screen size.</dd>
<dd>If <b>use_env</b> was called with <b>FALSE</b> for parameter, it stops here unless <b>use_tioctl</b> was also called with <b>TRUE</b> for parameter.</dd></dl>
<ul> <li>Then it asks for the screen size via operating system calls. If successful, it overrides the values from the terminal database.</li> <li>Finally (unless <b>use_env</b> was called with <b>FALSE</b> parameter), <i>ncurses</i> examines the <i>LINES</i> or <i>COLUMNS</i> environment variables, using a value in those to override the results from the operating system or terminal database.</li>
</ul>
<dl> 
 
<dd><i>curses</i> also updates the screen size in response to <i>SIGWINCH</i>, unless overridden by the <i>LINES</i> or <i>COLUMNS</i> environment variables,</dd>
</dl> <h3>use_tioctl</h3>
<p>The <b>use_tioctl</b> routine, if used, should be called before <b>initscr</b> or <b>newterm</b> are called (because those compute the screen size). After <b>use_tioctl</b> is called with <b>TRUE</b> as an argument, <i>ncurses</i> modifies the last step in its computation of screen size as follows:</p>
<ul> <li>checks whether the <i>LINES</i> and <i>COLUMNS</i> environment variables are set to a number greater than zero.</li> <li>for each, <i>ncurses</i> updates the corresponding environment variable with the value that it has obtained via operating system call or from the terminal database.</li> <li><i>ncurses</i> re-fetches the value of the environment variables so that it is still the environment variables that set the screen size.</li>
</ul>
<p>The <b>use_env</b> and <b>use_tioctl</b> routines combine as follows.</p>
<dl> 
 
<dd> <table> <tr style="border-bottom-style: solid;"> <td><b>use_env</b></td> <td><b>use_tioctl</b></td> <td><b>Summary</b></td> </tr> <tr> <td><b>TRUE</b></td> <td><b>FALSE</b></td> <td><i>ncurses</i> uses operating system calls unless overridden by <i>LINES</i> or <i>COLUMNS</i> environment variables; default.</td> </tr> <tr> <td><b>TRUE</b></td> <td><b>TRUE</b></td> <td><i>ncurses</i> updates <i>LINES</i> and <i>COLUMNS</i> based on operating system calls.</td> </tr> <tr> <td><b>FALSE</b></td> <td><b>TRUE</b></td> <td><i>ncurses</i> ignores <i>LINES</i> and <i>COLUMNS</i>, using operating system calls to obtain size.</td> </tr> </table> </dd>
</dl> <h3>putwin, getwin</h3>
<p>The <b>putwin</b> routine writes all data associated with window (or pad) <i>win</i> into the file to which <i>filep</i> points. This information can be later retrieved using the <b>getwin</b> function.</p>
<p>The <b>getwin</b> routine reads window related data stored in the file by <b>putwin</b>. The routine then creates and initializes a new window using that data. It returns a pointer to the new window. There are a few caveats:</p>
<ul> <li>the data written is a copy of the <i>WINDOW</i> structure, and its associated character cells. The format differs between the wide-character (<i>ncursesw</i>) and non-wide (<i>ncurses</i>) libraries. You can transfer data between the two, however.</li> <li>the retrieved window is always created as a top-level window (or pad), rather than a subwindow.</li> <li>the window's character cells contain the color pair <i>value</i>, but not the actual color <i>numbers</i>. If cells in the retrieved window use color pairs that have not been created in the application using <b>init_pair</b>, they will not be colored when the window is refreshed.</li>
</ul> <h3>delay_output</h3>
<p>The <b>delay_output</b> routine inserts an <i>ms</i> millisecond pause in output. Employ this function judiciously when terminal output uses padding, because <i>ncurses</i> transmits null characters (consuming CPU and I/O resources) instead of sleeping and requesting resumption from the operating system. Padding is used unless:</p>
<ul> <li>the terminal description has <b>npc</b> (<b>no_pad_char</b>) capability, or</li> <li>the environment variable <b>NCURSES_NO_PADDING</b> is set.</li>
</ul>
<p>If padding is not in use, <i>ncurses</i> uses <b>napms</b> to perform the delay. If the value of <i>ms</i> exceeds 30,000 (thirty seconds), it is capped at that value.</p> <h3>flushinp</h3>
<p>The <b>flushinp</b> routine throws away any typeahead that has been typed by the user and has not yet been read by the program.</p> <h2>RETURN VALUE</h2>
<p>Except for <b>flushinp</b>, functions that return integers return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>Functions that return pointers return a null pointer on failure.</p>
<p>In <i>ncurses</i>,</p>
<ul> <li><b>flushinp</b> returns <b>ERR</b> if the terminal was not initialized, and</li> <li><b>putwin</b> returns <b>ERR</b> if its associated <i><a href="/docs/linux/man/2-write/">write</a></i>(2) calls return <b>ERR</b>.</li>
</ul> <h2>NOTES</h2>
<p><b>wunctrl</b> is part of <i>ncurses</i>'s wide-character API, and is not available in its non-wide-character configuration.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p> <h3>filter</h3>
<p>The SVr4 documentation describes the action of <b>filter</b> only in the vaguest terms. The description here is adapted from X/Open Curses (which erroneously fails to describe the disabling of <b>cuu</b>).</p> <h3>delay_output padding</h3>
<p>The limitation to 30 seconds and the use of <b>napms</b> differ from other implementations.</p>
<ul> <li>SVr4 <i>curses</i> does not delay if no padding character is available.</li> <li>NetBSD <i>curses</i> uses <b>napms</b> when no padding character is available, but does not take timing into account when using the padding character.</li>
</ul>
<p>Neither limits the delay.</p> <h3>keyname</h3>
<p>The <b>keyname</b> function may return the names of user-defined string capabilities that are defined in the terminfo entry via the <b>-x</b> option of <b>tic</b>. This implementation automatically assigns at run-time key codes to user-defined strings that begin with “k”. The key codes start at KEY_MAX, but are not guaranteed to be the same value for different runs because user-defined codes are merged from all terminal descriptions that have been loaded. The <b>use_extended_names</b>(3NCURSES) function controls whether this data is loaded when the terminal description is read by the library.</p> <h3>nofilter, use_tioctl</h3>
<p>The <b>nofilter</b> and <b>use_tioctl</b> routines are specific to <i>ncurses</i>. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on <i>ncurses</i> extensions be conditioned using <b>NCURSES_VERSION</b>.</p> <h3>putwin/getwin file-format</h3>
<p>The <b>putwin</b> and <b>getwin</b> functions have several issues with portability:</p>
<dl> 
<dt>•</dt> 
<dd>The files written and read by these functions use an implementation-specific format. Although the format is an obvious target for standardization, it has been overlooked.</dd>
<dd>Interestingly enough, according to the copyright dates in Solaris source, the functions (along with <b>scr_init</b>, etc.) originated with the University of California, Berkeley (in 1982) and were later (in 1988) incorporated into SVr4. Oddly, there are no such functions in the 4.3BSD <i>curses</i> sources.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Most implementations simply dump the binary <i>WINDOW</i> structure to the file. These include SVr4 <i>curses</i>, NetBSD <i>curses</i>, and <i>PDCurses</i>, as well as older <i>ncurses</i> versions. This implementation (as well as <i>xcurses</i>, the X/Open variant of Solaris <i>curses</i>, dated 1995) uses textual dumps.</dd>
<dd>The implementations that use binary dumps use block I/O (<i><a href="/docs/linux/man/2-write/">write</a></i>(2) and <i><a href="/docs/linux/man/2-read/">read</a></i>(2) functions). Those that use textual dumps use buffered I/O. A few applications may happen to write extra data in the file using these functions. Doing that can run into problems mixing block and buffered I/O. This implementation reduces the problem on writes by flushing the output. However, reading from a file written using mixed schemes may not be successful.</dd></dl> <h3>unctrl, wunctrl</h3>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them. It states that <b>unctrl</b> and <b>wunctrl</b> will return a null pointer if unsuccessful. This implementation checks for three cases:</p>
<ul> <li>the parameter is a 7-bit US-ASCII code. This is the case that X/Open Curses documented.</li> <li>the parameter is in the range 128-159, i.e., a C1 control code. If <b>use_legacy_coding</b>(3NCURSES) has been called with a <b>2</b> parameter, <b>unctrl</b> returns the parameter, i.e., a one-character string with the parameter as the first character. Otherwise, it returns “~@”, “~A”, etc., analogous to “^@”, “^A”, C0 controls.</li>
</ul>
<dl> 
 
<dd>X/Open Curses does not document whether <b>unctrl</b> can be called before initializing <i>curses</i>. This implementation permits that, and returns the “~@”, etc., values in that case.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>parameter values outside the 0 to 255 range. <b>unctrl</b> returns a null pointer.</dd>
</dl>
<p>The strings returned by <b>unctrl</b> in this implementation are determined at compile time, showing C1 controls from the upper-128 codes with a “~” prefix rather than “^”. Other implementations have different conventions. For example, they may show both sets of control characters with “^”, and strip the parameter to 7 bits. Or they may ignore C1 controls and treat all of the upper-128 codes as printable. This implementation uses 8 bits but does not modify the string to reflect locale. The <b>use_legacy_coding</b>(3NCURSES) function allows the caller to change the output of <b>unctrl</b>.</p>
<p>Likewise, the <b>meta</b>(3NCURSES) function allows the caller to change the output of <b>keyname</b>, i.e., it determines whether to use the “M-” prefix for “meta” keys (codes in the range 128 to 255). Both <b>use_legacy_coding</b>(3NCURSES) and <b>meta</b>(3NCURSES) succeed only after <i>curses</i> is initialized. X/Open Curses does not document the treatment of codes 128 to 159. When treating them as “meta” keys (or if <b>keyname</b> is called before initializing <i>curses</i>), this implementation returns strings “M-^@”, “M-^A”, etc.</p>
<p>X/Open Curses documents <i>unctrl</i> as declared in <i>unctrl.h</i>, which <i>ncurses</i> does. However, <i>ncurses</i>'s <i>curses.h</i> includes <i>unctrl.h</i>, matching the behavior of SVr4 <i>curses</i>. Other implementations may not do that.</p> <h3>use_env, use_tioctl</h3>
<p>If <i>ncurses</i> is configured to provide the sp-functions extension, the state of <b>use_env</b> and <b>use_tioctl</b> may be updated before creating each <i>screen</i> rather than once only (<b>sp_funcs</b>(3NCURSES)). This feature of <b>use_env</b> is not provided by other implementations of <i>curses</i>.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>unctrl</i>, defining it as a macro in <i>unctrl.h</i>.</p>
<p>SVr2 (1984) added <i>delay_output</i>, <i>flushinp</i>, and <i>keyname</i>.</p>
<p>SVr3 (1987) supplied <i>filter</i>. Later that year, SVr3.1 brought <i>getwin</i> and <i>putwin</i>, reading and writing window dumps with <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) and <i><a href="/docs/linux/man/3-fwrite/">fwrite</a></i>(3), respectively.</p>
<p>SVr4 (1989) furnished <i>use_env</i>.</p>
<p>X/Open Curses Issue 4 (1995) specified <i>key_name</i> and <i>wunctrl</i>.</p>
<p><i>ncurses</i> 5.6 (2006) added <i>nofilter</i>, and 6.0 (2015) <i>use_tioctl</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>kernel</b>(3NCURSES), <b>scr_dump</b>(3NCURSES), <b>sp_funcs</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>legacy_coding</b>(3NCURSES)</p>

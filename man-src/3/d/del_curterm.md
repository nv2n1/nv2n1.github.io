---
title: "del_curterm(3)"
name: "del_curterm"
section: "3"
letter: "d"
url: "/docs/linux/man/3-del_curterm/"
description: "del_curterm, putp, restartterm, set_curterm, setupterm, tigetflag, tigetnum, tigetstr, tiparm, tiparm_s, tiscan_s, tparm, tputs, vid_attr, vid_puts, vidattr, vidputs – curses interfaces to terminfo database"
---

<p><b>del_curterm</b>, <b>putp</b>, <b>restartterm</b>, <b>set_curterm</b>, <b>setupterm</b>, <b>tigetflag</b>, <b>tigetnum</b>, <b>tigetstr</b>, <b>tiparm</b>, <b>tiparm_s</b>, <b>tiscan_s</b>, <b>tparm</b>, <b>tputs</b>, <b>vid_attr</b>, <b>vid_puts</b>, <b>vidattr</b>, <b>vidputs</b> - <i>curses</i> interfaces to <i>terminfo</i> database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
#include &lt;term.h&gt;
TERMINAL * cur_term;
const char * const boolnames[];
const char * const boolcodes[];
const char * const boolfnames[];
const char * const numnames[];
const char * const numcodes[];
const char * const numfnames[];
const char * const strnames[];
const char * const strcodes[];
const char * const strfnames[];
int setupterm(const char * term, int filedes, int * errret);
TERMINAL * set_curterm(TERMINAL * nterm);
int del_curterm(TERMINAL * oterm);
int restartterm(const char * term, int filedes, int * errret);
char * tparm(const char * str, ...);
	/* or */
char * tparm(const char * str, long p1 ... long p9);
int tputs(const char * str, int affcnt, int (* putc)(int));
int putp(const char * str);
int vidputs(chtype attrs, int (* putc)(int));
int vidattr(chtype attrs);
int vid_puts(attr_t attrs, short pair, void * opts, int (* putc)(int));
int vid_attr(attr_t attrs, short pair, void * opts);
int tigetflag(const char * cap-code);
int tigetnum(const char * cap-code);
char * tigetstr(const char * cap-code);
char * tiparm(const char * str, ...);
/* extensions */
char * tiparm_s(int expected, int mask, const char * str, ...);
int tiscan_s(int * expected, int * mask, const char * str);
/* deprecated */
int setterm(const char * term);</code></pre><h2>DESCRIPTION</h2>
<p>These lower-level functions of the <i>curses</i> standard must be called by programs that deal directly with the <i>terminfo</i> database to handle certain terminal capabilities, such as programming function keys. For all other functionality, <i>curses</i> functions are more suitable and their use is recommended.</p>
<p>None of these functions use (or are aware of) multibyte character strings such as UTF-8.</p>
<ul> <li>Capability names and codes use the POSIX portable character set.</li> <li>Capability string values have no associated encoding; they are strings of 8-bit characters.</li>
</ul> <h3>Initialization</h3>
<p>Call <b>setupterm</b> from your application to have <i>terminfo</i> manage the terminal device; this action initializes the terminal-dependent variables listed in <b>terminfo_variables</b>(3NCURSES). (A <i>curses</i> application calling <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES) achieves the same result.) Applications can use the terminal capabilities either directly, by object definitions corresponding to capability names and codes (see <b>terminfo_variables</b>(3NCURSES)) or by calling the functions documented here. <b>setupterm</b> initializes the <i>terminfo</i> variables <b>lines</b> and <b>columns</b> as described in <b>use_env</b>(3NCURSES).</p>
<p>Pass parameterized string capability values through <b>tparm</b> to instantiate them. All <i>terminfo</i> strings (including the output of <b>tparm</b>) should be sent to the terminal device with <b>tputs</b> or <b>putp</b>. Call <b>reset_shell_mode</b>(3NCURSES) to restore the terminal modes before exiting. (A <i>curses</i> application calling <b>endwin</b>(3NCURSES) achieves the same result.)</p>
<p>Programs that use cursor addressing should emit certain capabilities at specific times. Specifically, output</p>
<ul> <li><b>enter_ca_mode</b> upon startup, and</li> <li><b>exit_ca_mode</b> before exiting.</li>
</ul>
<p>Programs that execute shell subprocesses should</p>
<ul> <li>call <b>reset_shell_mode</b>(3NCURSES) and output <b>exit_ca_mode</b> before the shell is called, and</li> <li>output <b>enter_ca_mode</b> and call <b>reset_prog_mode</b>(3NCURSES) after returning from the shell.</li>
</ul>
<p><b>setupterm</b> reads in the <i>terminfo</i> database, initializing the <i>terminfo</i> structures, but does not set up the output virtualization structures used by <i>curses</i>. Its parameters follow.</p> <dl> 
<dt><i>term</i></dt> 
<dd>is the terminal type, a character string. If <i>term</i> is null, the environment variable <i>TERM</i> is read.</dd> 
<dt><i>filedes</i></dt> 
<dd>is the file descriptor used for getting and setting terminal I/O modes.</dd>
<dd>Higher-level applications use <b>newterm</b>(3NCURSES) to initialize the terminal, passing an output <i>stream</i> rather than a <i>descriptor</i>. In <i>curses</i>, the two are the same because <b>newterm</b> calls <b>setupterm</b>, passing the file descriptor derived from its output stream parameter.</dd></dl>
<dl> 
<dt><i>errret</i></dt> 
<dd>points to an optional location where an error status can be returned to the caller. If <i>errret</i> is not null, then <b>setupterm</b> returns <b>OK</b> or <b>ERR</b> and stores a status value in the integer pointed to by <i>errret</i>. A return value of <b>OK</b> combined with status of <b>1</b> in <i>errret</i> is normal.</dd>
<dd>If <b>ERR</b> is returned, examine <i>errret</i>.</dd></dl> <dl> 
<dt><b>1</b></dt> 
<dd>means that the terminal is a hard-copy type (lacks destructive backspace), and cannot be used for <i>curses</i> applications. The library determines this fact by checking the terminal type's <b>hardcopy</b> (<b>hc</b>) capability.</dd> 
<dt><b>0</b></dt> 
<dd>means that the terminal could not be found, or that it is a generic type, having too little information for <i>curses</i> applications to run.</dd>
<dd><b>setupterm</b> determines if the entry is a generic type by checking the <b>generic_type</b> (<b>gn</b>) capability.</dd></dl>
<dl> 
<dt><b>-1</b></dt> 
<dd>means that the <i>terminfo</i> database could not be found.</dd>
<dd>If <i>errret</i> is null, <b>setupterm</b> reports an error message upon finding an error and exits. Thus, the simplest call is:</dd><dd> <pre>setupterm((char *) NULL, 1, (int *) NULL);
    </pre> </dd>
<dd>which uses all the defaults and sends the output to <i>stdout</i>.</dd></dl> <h3>The Terminal State</h3>
<p><b>setupterm</b> stores its information about the terminal in a <i>TERMINAL</i> structure pointed to by the global variable <b>cur_term</b>. If it detects an error, or decides that the terminal is unsuitable (hardcopy or generic), it discards this information, making it unavailable to applications.</p>
<p>If <b>setupterm</b> is called repeatedly for the same terminal type, it reuses the information. It maintains only one copy of a given type's capabilities in memory. If called for different types, <b>setupterm</b> allocates new storage for each set of terminal capabilities.</p>
<p><b>set_curterm</b> sets <b>cur_term</b> to <i>nterm</i>, making all of the <i>terminfo</i> Boolean, numeric, and string capabilities use the values from <i>nterm</i>. It returns the old value of <b>cur_term</b>.</p>
<p><b>del_curterm</b> releases the memory pointed to by <i>oterm</i>. If <i>oterm</i> is the same as <b>cur_term</b>, references to any of the <i>terminfo</i> Boolean, numeric, and string capabilities thereafter may refer to invalid memory locations until <b>setupterm</b> is called again.</p>
<p><b>restartterm</b> is similar to <b>setupterm</b>, but is intended for use after restoring program memory to a previous state (for example, when reloading an application that has been suspended from one terminal session and restored in another). <b>restartterm</b> assumes that the display dimensions and the input and output options are the same as when memory was saved, but the terminal type and line speed may differ. Accordingly, <b>restartterm</b> saves relevant terminal state, calls <b>setupterm</b>, then restores that state.</p> <h3>Formatting Output</h3>
<p><b>tparm</b> instantiates the string <i>str</i> with parameters <i>pi</i>. It returns a pointer to a character string representing <i>str</i> with the parameters applied to “%” expressions within. Application developers should keep in mind some quirks of the interface.</p>
<ul> <li>Although <b>tparm</b>'s actual parameters may be integers or strings, the prototype expects <i>long</i> (integer) values.</li> <li>Aside from the <b>set_attributes<b></b></b> (<b>sgr</b>) capability, most terminal capabilities require no more than one or two parameters.</li> <li>Padding information is ignored by <b>tparm</b>; it is interpreted by <b>tputs</b>.</li> <li>The capability string is null-terminated. Use “\200” where an ASCII NUL is needed in the output.</li>
</ul>
<p><b>tiparm</b> is a newer form of <b>tparm</b> that uses <i>stdarg.h</i> rather than a fixed-length parameter list. Its numeric parameters are <i>int</i>s rather than <i>long</i>s.</p>
<p><b>tparm</b> and <b>tiparm</b> assume that the application passes parameters consistent with the terminal description. <i>ncurses</i> provides two extensions as alternatives to deal with untrusted data.</p>
<dl> 
<dt>•</dt> 
<dd>The <b>tiparm_s</b> extension is a safer formatting function than <b>tparm</b> or <b>tiparm</b>, because it allows the developer to tell the <i>curses</i> library how many parameters to expect in the parameter list, and which may be string parameters.</dd>
<dd>The <i>mask</i> parameter has one bit set for each of the parameters (up to 9) passed as <i>char</i> pointers rather than numbers.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The extension <b>tiscan_s</b> allows the application to inspect a formatting capability to see what the <i>curses</i> library would assume.</dd>
</dl> <h3>Output Functions</h3>
<p>String capabilities can contain <i>padding</i>, a time delay (accommodating performance limitations of hardware terminals) expressed as <b>$&lt;</b><i>n</i><b>&gt;</b>, where <i>n</i> is a nonnegative integral count of milliseconds. If <i>n</i> exceeds 30,000 (thirty seconds), <i>ncurses</i> caps it at that value.</p>
<p><b>tputs</b> interprets time delays in the string <i>str</i> and acts upon them.</p>
<ul> <li>The <i>str</i> parameter must be a <i>terminfo</i> string capability or the return value of <b>tparm</b> or <b>tiparm</b>.</li> <li><i>affcnt</i> is the number of lines affected, or <b>1</b> if not applicable.</li> <li><i>putc</i> is a <i>putchar</i>-like function to which the characters are passed, one at a time.</li>
</ul>
<p><b>tputs</b> processes each time delay with the <b>delay_output</b>(3NCURSES) function, routing any resulting padding characters through this function.</p>
<p><b>putp</b> calls “<b>tputs(</b><i>str</i><b>, 1, putchar)</b>”. The output of <b>putp</b> always goes to <i>stdout</i>, rather than the <i>filedes</i> specified in <b>setupterm</b>.</p>
<p><b>vidputs</b> displays the string on the terminal in the video attribute mode <i>attrs</i>, which is any combination of the attributes listed in <b>ncurses</b>(3NCURSES). The characters are passed to the <i>putchar</i>-like function <i>putc</i>.</p>
<p><b>vidattr</b> is like <b>vidputs</b>, except that it outputs through <i><a href="/docs/linux/man/3-putchar/">putchar</a></i>(3).</p>
<p><b>vid_attr</b> and <b>vid_puts</b> correspond to <b>vidattr</b> and <b>vidputs</b>, respectively. They use multiple parameters to represent the character attributes and color; namely,</p>
<ul> <li><i>attrs</i>, of type <i>attr_t</i>, for the attributes and</li> <li><i>pair</i>, of type <i>short</i>, for the color pair number.</li>
</ul>
<p>Use the attribute constants prefixed with “<b>WA_</b>” with <b>vid_attr</b> and <b>vid_puts</b>.</p>
<p>X/Open Curses reserves the <i>opts</i> argument for future use, saying that applications must provide a null pointer for that argument; but see section “EXTENSIONS” below.</p>
<p>While <b>putp</b> is a lower-level function that does not use higher-level <i>curses</i> state, <i>ncurses</i> declares it in <i>curses.h</i> because System V did so (see section “HISTORY” below).</p> <h3>Terminal Capability Functions</h3>
<p><b>tigetflag</b>, <b>tigetnum</b>, and <b>tigetstr</b> return the value of the capability corresponding to the <i>terminfo</i> <i>cap-code</i>, such as <b>xenl</b>, passed to them. The <i>cap-code</i> for each capability is given in the table column of that name in the “Capabilities” section of <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5).</p>
<p>These functions return special values to denote errors.</p>
<p><b>tigetflag</b> returns</p>
<dl> 
<dt><b>-1</b></dt> 
<dd>if <i>cap-code</i> is not a Boolean capability, or</dd> 
<dt><b>0</b></dt> 
<dd>if it is canceled or absent from the terminal description.</dd>
</dl>
<p><b>tigetnum</b> returns</p>
<dl> 
<dt><b>-2</b></dt> 
<dd>if <i>cap-code</i> is not a numeric capability, or</dd> 
<dt><b>-1</b></dt> 
<dd>if it is canceled or absent from the terminal description.</dd>
</dl>
<p><b>tigetstr</b> returns</p>
<dl> 
<dt><b>(char *)-1</b></dt> 
<dd>if <i>cap-code</i> is not a string capability, or</dd> 
<dt><b>NULL</b></dt> 
<dd>if it is canceled or absent from the terminal description.</dd>
</dl> <h3>Terminal Capability Names</h3>
<p>These null-terminated arrays contain</p>
<ul> <li>the short <i>terminfo</i> names (“codes”),</li> <li>the <i>termcap</i> names (“names”), and</li> <li>the long <i>terminfo</i> names (“fnames”)</li>
</ul>
<p>for each standard <i>terminfo</i> capability name.</p>
 <pre><b>const char *boolnames[]</b>, <b>*boolcodes[]</b>, <b>*boolfnames[]</b>
<b>const char *numnames[]</b>, <b>*numcodes[]</b>, <b>*numfnames[]</b>
<b>const char *strnames[]</b>, <b>*strcodes[]</b>, <b>*strfnames[]</b></pre> <h3>Releasing Memory</h3>
<p>Each successful call to <b>setupterm</b> allocates memory to hold the terminal description. As a side effect, it sets <b>cur_term</b> to point to this memory. If an application calls</p> <pre>del_curterm(cur_term);
</pre><p>the memory will be freed.</p><p>The formatting functions <b>tparm</b> and <b>tiparm</b> extend the storage allocated by <b>setupterm</b> as follows.</p>
<ul> <li>They add the “static” <i>terminfo</i> variables [a-z]. Before <i>ncurses</i> 6.3, those were shared by all screens. With <i>ncurses</i> 6.3, those are allocated per screen. See <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5).</li> <li>To improve performance, <i>ncurses</i> 6.3 caches the result of analyzing <i>terminfo</i> strings for their parameter types. That is stored as a binary tree referenced from the <i>TERMINAL</i> structure.</li>
</ul>
<p>The higher-level <b>initscr</b> and <b>newterm</b> functions use <b>setupterm</b>. Normally they do not free this memory, but it is possible to do that using the <b>delscreen</b>(3NCURSES) function.</p> <h2>RETURN VALUE</h2>
<p>Functions that return integers return <b>ERR</b> upon failure and <b>OK</b> upon success.</p>
<p>In <i>ncurses</i>,</p>
<dl> 
<dt><b>del_curterm</b></dt> 
<dd>fails if its terminal parameter is null.</dd> 
<dt><b>putp</b></dt> 
<dd>calls <b>tputs</b>, returning the same error codes.</dd> 
<dt><b>restartterm</b></dt> 
<dd>fails if the associated call to <b>setupterm</b> returns <b>ERR</b>.</dd> 
<dt><b>setupterm</b></dt> 
<dd>fails if it cannot allocate enough memory, or create the initial windows (<b>stdscr</b>, <b>curscr</b>, and <b>newscr</b>). Other error conditions are documented above.</dd> 
<dt><b>tparm</b></dt> 
<dd>returns a null pointer if the capability would require unexpected parameters; that is, too many, too few, or incorrect types (strings where integers are expected, or vice versa).</dd> 
<dt><b>tputs</b></dt> 
<dd>fails if the string parameter is null. It does not detect I/O errors: X/Open Curses states that <b>tputs</b> ignores the return value of the output function <i>putc</i>.</dd>
</dl> <h2>NOTES</h2>
<p>The <b>vid_attr</b> function in <i>ncurses</i> is a special case. It was originally implemented based on a draft of X/Open Curses, as a macro, before other parts of the <i>ncurses</i> wide-character API were developed, and unlike the other wide-character functions, is also provided in the non-wide-character configuration.</p> <h2>EXTENSIONS</h2>
<p>The functions marked as extensions originated in <i>ncurses</i>, and are not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation.</p>
<p><i>ncurses</i> allows <i>opts</i> to be a pointer to <i>int</i>, which overrides the <i>pair</i> (<i>short</i>) argument.</p> <h2>PORTABILITY</h2>
<p>Except for <i>setterm</i>, X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>SVr4 describes a successful return value except where “otherwise noted” as “an integer value other than <i>ERR</i>”.</p> <h3>Header Files</h3>
<p>On legacy <i>curses</i> systems, include <i>curses.h</i> and <i>term.h</i> in that order to make visible the definitions of the string arrays storing the capability names and codes.</p> <h3>Compatibility Macros</h3>
<p><i>ncurses</i> implements a few macros for early System V <i>curses</i> compatibility (see section “HISTORY” below). They include <i>crmode</i>, <i>fixterm</i>, <i>gettmode</i>, <i>nocrmode</i>, <i>resetterm</i>, <i>saveterm</i>, and <i>setterm</i>.</p>
<p>In SVr4, these are found in <i>curses.h</i>, but except for <i>setterm</i>, are likewise macros. The one function, <i>setterm</i>, is mentioned in the manual page. It further notes that <i>setterm</i> was replaced by <i>setupterm</i>, stating that the call</p> <pre>setupterm(<i>term</i>, 1, (int *)0)
</pre><p>provides the same functionality as</p><pre>setterm(<i>term</i>)
</pre><p>and discouraging the latter for new programs.</p><h3>Legacy Data</h3>
<p><i>setupterm</i> copies the terminal name to the array <i>ttytype</i>. This behavior is not specified by X/Open Curses, but is assumed by some applications.</p>
<p>Other implementations may not declare the capability name arrays. Some provide them without declaring them. X/Open Curses does not specify them.</p>
<p>Extended terminal capability names, as defined by “<b>tic -x</b>”, are not stored in the arrays described here.</p> <h3>Output Buffering</h3>
<p>Older versions of <i>ncurses</i> assumed that the file descriptor passed to <i>setupterm</i> from <i>initscr</i> or <i>newterm</i> used buffered I/O, and wrote to the corresponding <i>stdio</i> stream. In addition to the limitation that the terminal was left in block-buffered mode on exit (like System V <i>curses</i>), it was problematic because <i>ncurses</i> did not allow a reliable way to clean up on receiving <i>SIGTSTP</i>.</p>
<p><i>ncurses</i> 6.<i>x</i> uses output buffers managed directly by <i>ncurses</i>. The lower-level functions described here that write to the terminal device do so via the standard output stream; they thus are not signal-safe. The higher-level functions in <i>ncurses</i> employ alternate versions of these functions using a more reliable buffering scheme.</p> <h3>Function Prototypes</h3>
<p>The X/Open Curses prototypes are based on the SVr4 <i>curses</i> header declarations, which were defined at the same time the C language was first standardized in the late 1980s.</p>
<dl> 
<dt>•</dt> 
<dd>X/Open Curses uses <i>const</i> less effectively than a later design might, sometimes applying it needlessly to function parameters that are passed by value (and therefore copied), and in most cases overlooking parameters that normally would benefit from <i>const</i>. Passing <i>const</i>-qualified parameters to functions that do not declare them <i>const</i> may prevent the program from compiling. On the other hand, “writable strings” are an obsolescent C language feature.</dd>
<dd>As an extension, <i>ncurses</i> can be configured to change the function prototypes to use the <i>const</i> keyword. The <i>ncurses</i> ABI 6 enables this feature by default.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>X/Open Curses prototypes <i>tparm</i> with a fixed number of parameters, rather than a variable argument list.</dd>
<dd><i>ncurses</i> uses a variable argument list, but can be configured to use the fixed-parameter list. Portable applications should provide nine parameters after the format; zeroes are fine for this purpose.</dd> 
 
<dd>In response to review comments by Thomas E. Dickey, X/Open Curses Issue 7 proposed the <i>tiparm</i> function in mid-2009.</dd> 
 
<dd>While <i>tiparm</i> is always provided in <i>ncurses</i>, the older form is available only as a build-time configuration option. If not specially configured, <i>tparm</i> is the same as <i>tiparm</i>.</dd></dl>
<p>Both forms of <i>tparm</i> have drawbacks.</p>
<dl> 
<dt>•</dt> 
<dd>Most calls to <i>tparm</i> require only one or two parameters. Passing nine on each call is awkward.</dd>
<dd>Using <i>long</i> for the numeric parameter type is a workaround to make the parameter use the same amount of stack memory as a pointer. That approach dates to the mid-1980s, before C was standardized. Since ANSI C (1989), C language standards do not require a pointer to fit in a <i>long</i>).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Providing the right number of parameters for a variadic function such as <i>tiparm</i> can be a problem, in particular for string parameters. However, only a few <i>terminfo</i> capabilities use string parameters (for instance, the ones used for programmable function keys).</dd>
<dd>The <i>ncurses</i> library checks usage of these capabilities, and returns <i>ERR</i> if the capability mishandles string parameters. But it cannot check if a calling program provides strings in the right places for the <i>tparm</i> calls.</dd> 
 
<dd><i>ncurses</i>'s <b><a href="/docs/linux/man/1-tput/">tput</a></b>(1) checks its use of these capabilities with a table, so that it calls <i>tparm</i> correctly.</dd></dl> <h3>Special <i>TERM</i> treatment</h3>
<p>If <i>ncurses</i> is configured to use a terminal driver that does not employ the POSIX <i>termios</i> API, as with the MinGW port,</p>
<dl> 
<dt>•</dt> 
<dd><i>setupterm</i> interprets a missing or empty <i>TERM</i> variable as the special value “unknown”.</dd>
<dd>SVr4 <i>curses</i> uses the special value “dumb”.</dd> 
 
<dd>The difference between the two is that the former uses the <b>generic_type</b> (<b>gn</b>) <i>terminfo</i> capability, while the latter does not. A generic terminal is unsuitable for full-screen applications.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>setupterm</i> allows explicit use of the Microsoft Windows console driver by checking whether the <i>TERM</i> environment variable has the value “#win32con” or an abbreviation of that string.</dd>
</dl> <h3>Other Portability Issues</h3>
<p>In SVr4, <i>set_curterm</i> returns an <i>int</i>, <i>OK</i> or <i>ERR</i>. We have chosen to implement the X/Open Curses semantics.</p>
<p>In SVr4, the third argument of <i>tputs</i> has the type “<b>int (*)(char)</b>”.</p>
<p>At least one implementation of X/Open Curses (Solaris <i>xcurses</i>) returns a value other than <i>OK</i> or <i>ERR</i> from <i>tputs</i>. It instead returns the length of the string, and does no error checking.</p>
<p>Very old versions of AIX <i>curses</i> required inclusion of <i>curses.h</i> before <i>term.h</i>.</p> <h2>HISTORY</h2>
<p>SVr2 (1984) introduced the <i>terminfo</i> feature. Its programming manual mentioned the following low-level functions.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Function</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>fixterm</i></td> <td>restore terminal to “in <i>curses</i>” state</td> </tr> <tr> <td><i>gettmode</i></td> <td>establish current terminal modes</td> </tr> <tr> <td><i>mvcur</i></td> <td>low level cursor motion</td> </tr> <tr> <td><i>putp</i></td> <td>use <i>tputs</i> to send characters via <i>putchar</i></td> </tr> <tr> <td><i>resetterm</i></td> <td>set terminal modes to “out of <i>curses</i>” state</td> </tr> <tr> <td><i>resetty</i></td> <td>reset terminal flags to stored value</td> </tr> <tr> <td><i>saveterm</i></td> <td>save current modes as “in <i>curses</i>” state</td> </tr> <tr> <td><i>savetty</i></td> <td>store current terminal flags</td> </tr> <tr> <td><i>setterm</i></td> <td>establish terminal with given type</td> </tr> <tr> <td><i>setupterm</i></td> <td>establish terminal with given type</td> </tr> <tr> <td><i>tparm</i></td> <td>interpolate parameters into string capability</td> </tr> <tr> <td><i>tputs</i></td> <td>apply padding information to a string</td> </tr> <tr> <td><i>vidattr</i></td> <td>like <i>vidputs</i>, but output through <i>putchar</i></td> </tr> <tr> <td><i>vidputs</i></td> <td>write string to terminal, applying specified attributes</td> </tr>
</table>
<p>The programming manual also mentioned functions provided for <i>termcap</i> compatibility (commenting that they “may go away at a later date”).</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Function</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>tgetent</i></td> <td>look up <i>termcap</i> entry for given <i>name</i></td> </tr> <tr> <td><i>tgetflag</i></td> <td>get Boolean entry for given <i>id</i></td> </tr> <tr> <td><i>tgetnum</i></td> <td>get numeric entry for given <i>id</i></td> </tr> <tr> <td><i>tgetstr</i></td> <td>get string entry for given <i>id</i></td> </tr> <tr> <td><i>tgoto</i></td> <td>apply parameters to given capability</td> </tr> <tr> <td><i>tputs</i></td> <td>write characters via a function parameter, applying padding</td> </tr>
</table>
<p>Early <i>terminfo</i> programs obtained capability values from the <i>TERMINAL</i> structure initialized by <i>setupterm</i>.</p>
<p>SVr3 (1987) extended <i>terminfo</i> by adding functions to retrieve capability values (like the <i>termcap</i> interface), and reusing <i>tgoto</i> and <i>tputs</i>.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Function</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>tigetflag</i></td> <td>get Boolean entry for given <i>id</i></td> </tr> <tr> <td><i>tigetnum</i></td> <td>get numeric entry for given <i>id</i></td> </tr> <tr> <td><i>tigetstr</i></td> <td>get string entry for given <i>id</i></td> </tr>
</table>
<p>SVr3 also replaced several of the SVr2 <i>terminfo</i> functions that had no counterpart in the <i>termcap</i> interface, documenting them as obsolete.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Function</b></td> <td><b>Replaced by</b></td> </tr> <tr> <td><i>crmode</i></td> <td><i>cbreak</i></td> </tr> <tr> <td><i>fixterm</i></td> <td><i>reset_prog_mode</i></td> </tr> <tr> <td><i>gettmode</i></td> <td><i></i>n/a<i></i></td> </tr> <tr> <td><i>nocrmode</i></td> <td><i>nocbreak</i></td> </tr> <tr> <td><i>resetterm</i></td> <td><i>reset_shell_mode</i></td> </tr> <tr> <td><i>saveterm</i></td> <td><i>def_prog_mode</i></td> </tr> <tr> <td><i>setterm</i></td> <td><i>setupterm</i></td> </tr>
</table>
<p>SVr3 kept the <i>mvcur</i>, <i>vidattr</i>, and <i>vidputs</i> functions, along with <i>putp</i>, <i>tparm</i>, and <i>tputs</i>. The latter were needed to support padding, and to handle capabilities accessed by functions such as <i>vidattr</i> (which used more than the two parameters supported by <i>tgoto</i>).</p>
<p>SVr3 introduced the functions for switching between terminal descriptions; for example, <i>set_curterm</i>. Some changes reflected incremental improvements to the SVr2 library.</p>
<ul> <li>The <i>TERMINAL</i> type definition was introduced in SVr3.01, for the <i>term</i> structure provided in SVr2.</li> <li>Various global variables such as <i>boolnames</i> were mentioned in the programming manual at this point, though the variables had been provided in SVr2.</li>
</ul>
<p>SVr4 (1989) added the <i>vid_attr</i> and <i>vid_puts</i> functions.</p>
<p>Other low-level functions are declared in the <i>curses</i> header files of Unix systems, but none are documented. Those noted as “obsolete” by SVr3 remained in use by System V's <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) editor.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>kernel</b>(3NCURSES), <b>memleaks</b>(3NCURSES), <b>termcap</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b><a href="/docs/linux/man/3-putc/">putc</a></b>(3), <b>terminfo_variables</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

---
title: "tgetflag(3)"
name: "tgetflag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgetflag/"
description: "PC, UP, BC, ospeed, tgetent, tgetflag, tgetnum, tgetstr, tgoto, tputs – curses emulation of termcap"
---

<p><b>PC</b>, <b>UP</b>, <b>BC</b>, <b>ospeed</b>, <b>tgetent</b>, <b>tgetflag</b>, <b>tgetnum</b>, <b>tgetstr</b>, <b>tgoto</b>, <b>tputs</b> - <i>curses</i> emulation of <i>termcap</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
#include &lt;term.h&gt;
char PC;
char * UP;
char * BC;
short ospeed;
int tgetent(char * bp, const char * name);
int tgetflag(const char * id);
int tgetnum(const char * id);
char * tgetstr(const char * id, char ** sbuf);
char * tgoto(const char * cap, int col, int row);
int tputs(const char * str, int affcnt, int (* putc)(int));</code></pre><h2>DESCRIPTION</h2>
<p><i>ncurses</i> provides the foregoing variables and functions as a compatibility layer for programs that use the <i>termcap</i> library. The API is the same, but behavior is emulated using the <i>terminfo</i> database. Thus, it can be used only to query the capabilities of terminal database entries for which a <i>terminfo</i> entry has been compiled.</p> <h3>Initialization</h3>
<p><b>tgetent</b> loads the terminal database entry for <i>name</i>; see <b><a href="/docs/linux/man/7-term/">term</a></b>(7). This must be done before calling any of the other functions. It returns</p> <dl> 
<dt><b>1</b></dt> 
<dd>on success,</dd> 
<dt><b>0</b></dt> 
<dd>if there is no such entry (or if the matching entry describes a generic terminal, having too little information for <i>curses</i> applications to run), and</dd> 
<dt><b>-1</b></dt> 
<dd>if the <i>terminfo</i> database could not be found.</dd>
</dl> <p>This implementation differs from those of historical <i>termcap</i> libraries.</p>
<ul> <li><i>ncurses</i> ignores the buffer pointer <i>bp</i>, as do other <i>termcap</i> implementations conforming to portions of X/Open Curses now withdrawn. The BSD <i>termcap</i> library would store a copy of the terminal type description in the buffer referenced by this pointer. <i>terminfo</i> stores terminal type descriptions in compiled form, which is not the same thing.</li> <li>The meanings of the return values differ. The BSD <i>termcap</i> library does not check whether the terminal type description includes the <b>generic</b> (<b>gn</b>) capability, nor whether the terminal type description supports an addressable cursor, a property essential for any <i>curses</i> implementation to operate.</li>
</ul> <h3>Retrieving Capability Values</h3>
<p><b>tgetflag</b> reports the Boolean entry for <i>id</i>, or zero if it is not available.</p>
<p><b>tgetnum</b> obtains the numeric entry for <i>id</i>, or -1 if it is not available.</p>
<p><b>tgetstr</b> returns the string entry for <i>id</i>, or <i>NULL</i> if it is not available. Use <b>tputs</b> to output the string returned. The <i>sbuf</i> parameter is used as follows.</p>
<ul> <li>It is assumed to be the address of a pointer to a buffer managed by the calling application.</li> <li>However, <i>ncurses</i> checks to ensure that <i>sbuf</i> is not <i>NULL</i>, and that the pointer obtained by dereferencing <i>sbuf</i> is also not <i>NULL</i>. If either check fails, <i>ncurses</i> ignores <i>sbuf</i>.</li> <li>If the checks succeed, <i>ncurses</i> also copies the return value to the buffer pointed to by <i>sbuf</i>, and the library updates <i>sbuf</i> to point past the null character terminating this value.</li> <li>The return value itself is an address in the terminal type description loaded into memory.</li>
</ul> <h3>Applying String Capabilities</h3>
<p>String capabilities can be parameterized; see subsection “Parameterized Strings” in <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5). <b>tgoto</b> applies its second and third arguments to the parametric placeholders in the capability stored in the first argument.</p>
<ul> <li>The capability may contain padding specifications; see subsection “Delays and Padding” of <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5). The output of <b>tgoto</b> should thus be passed to <b>tputs</b> rather than some other output function such as <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3).</li> <li>While <b>tgoto</b> is assumed to be used for the two-parameter cursor positioning capability, <i>termcap</i> applications also use it for single-parameter capabilities.</li>
</ul>
<dl> 
 
<dd>Doing so reveals a quirk in <b>tgoto</b>: most hardware terminals use cursor addressing with <i>row</i> first, but the original developers of the <i>termcap</i> interface chose to put the <i>col</i> (column) parameter first. The <b>tgoto</b> function swaps the order of its parameters. It does this even for calls requiring only a single parameter. In that case, the first parameter is merely a placeholder.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Normally the <i>ncurses</i> library is compiled without full <i>termcap</i> support. In that case, <b>tgoto</b> uses an internal version of <b>tparm</b>(3NCURSES) (a more capable function).</dd>
<dd>Because it uses <b>tparm</b> internally, <b>tgoto</b> is able to use some <i>terminfo</i> features, but not all. In particular, it allows only numeric parameters; <b>tparm</b> supports string parameters.</dd> 
 
<dd>However, <b>tparm</b> is not a <i>termcap</i> feature, and portable <i>termcap</i> applications should not rely upon its availability.</dd></dl>
<p><b>tputs</b> is described in <b>terminfo</b>(3NCURSES). It can retrieve capabilities by either <i>termcap</i> or <i>terminfo</i> code.</p> <h3>Global Variables</h3>
<p><b>tgetent</b> sets the variables <b>PC</b>, <b>UP</b>, and <b>BC</b> to the <i>terminfo</i> entry's data for <b>pad_char</b> (<b>pad</b>), <b>cursor_up</b> (<b>cuu1</b>), and <b>backspace_if_not_bs</b> (<b>OTbs</b>), respectively. <i>ncurses</i> does not employ <b>cuu1</b> internally. <b>delay_output</b>(3NCURSES) uses <b>pad</b>, while <b>tgoto</b> emulation uses the obsolete <i>termcap</i> capability <b>bs</b>, represented in <i>ncurses</i> <i>terminfo</i> as “OTbs”. <i>ncurses</i> assigns the variable <b>ospeed</b> a system-specific value to encode the terminal's data rate.</p> <h3>Releasing Memory</h3>
<p>The <i>termcap</i> functions provide no means of freeing memory, because legacy <i>termcap</i> implementations used only the storage provided by the caller via <b>tgetent</b> and <b>tgetstr</b>. Those buffers are unused in <i>terminfo</i>.</p>
<p>By contrast, <i>terminfo</i> allocates memory. It uses <b>setupterm</b>(3NCURSES) to obtain the data used by <b>tgetent</b> and the functions that retrieve capability values. One could use</p> <pre>del_curterm(cur_term);
</pre><p>to free this memory, but there is an additional complication with <i>ncurses</i>. It uses a fixed-size pool of storage locations, one per value of the terminal name parameter given to <b>tgetent</b>. The <i><a href="/docs/linux/man/1-screen/">screen</a></i>(1) program relies upon this arrangement to improve its performance.</p><p>An application that uses only the <i>termcap</i> functions, not the higher-level <i>curses</i> API, could release the memory using <b>del_curterm</b>(3NCURSES), because the pool is freed using other functions; see <b>memleaks</b>(3NCURSES).</p> <h2>RETURN VALUE</h2>
<p>The return values of <b>tgetent</b>, <b>tgetflag</b>, <b>tgetname</b>, and <b>tgetstr</b> are documented above.</p>
<p><b>tgoto</b> returns <i>NULL</i> on error. Error conditions include:</p>
<ul> <li>uninitialized state (<b>tgetent</b> was not called successfully),</li> <li><i>cap</i> being a null pointer,</li> <li><i>cap</i> referring to a canceled capability,</li> <li><i>cap</i> being a capability with string-valued parameters (a <i>terminfo</i>-only feature), and</li> <li><i>cap</i> being a capability with more than two parameters.</li>
</ul>
<p>See <b>terminfo</b>(3NCURSES) regarding <b>tputs</b>.</p> <h2>NOTES</h2>
<p><i>ncurses</i> compares only the first two characters of the <i>id</i> parameter of <b>tgetflag</b>, <b>tgetnum</b>, and <b>tgetstr</b> to the capability names in the database.</p> <h2>PORTABILITY</h2>
<p>These functions are no longer standardized (and the variables never were); see section “HISTORY” below. <i>ncurses</i> provides them to support legacy applications; they should not be used in new programs.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>Neither X/Open Curses nor the SVr4 man pages documented the return values of <i>tgetent</i> correctly, though all three shown here were in fact returned ever since SVr1. In particular, an omission in the X/Open Curses specification has been misinterpreted to mean that <i>tgetent</i> returns <i>OK</i> or <i>ERR</i>. Because the purpose of these functions is to provide compatibility with the <i>termcap</i> library, that is a defect in X/Open Curses Issue 4 Version 2 rather than in <i>ncurses</i>.</p> <h3>Compatibility with BSD <i>termcap</i></h3>
<p><i>ncurses</i> provides externally visible variables to support certain <i>termcap</i> applications. However, their correct usage is poorly documented; for example, it is unclear when reading and writing them is meaningful. In particular, some applications are reported to declare and/or modify <i>ospeed</i>.</p>
<p>The constraint that only the first two characters of the <i>id</i> parameter are looked up in the terminal database escapes many application developers. The BSD <i>termcap</i> library did not require a trailing null character after the capability identifier passed to <i>tgetstr</i>, <i>tgetnum</i>, and <i>tgetflag</i>. Some applications thus assume that the <i>termcap</i> interface does not require the trailing null character for the capability identifier. <i>ncurses</i> disallows matches by the <i>termcap</i> interface against extended capability names that are longer than two characters; see <b><a href="/docs/linux/man/5-user_caps/">user_caps</a></b>(5).</p>
<p>The BSD <i>termcap</i> function <i>tgetent</i> returns the text of a <i>termcap</i> entry in the buffer passed as an argument. <i>ncurses</i>, like other <i>terminfo</i> implementations, does not store terminal type descriptions as text. It sets the buffer contents to a null-terminated string.</p> <h3>Header File</h3>
<p><i>ncurses</i> includes a <i>termcap.h</i> header file for compatibility with other implementations, but it is rarely used because the other implementations are not mutually compatible; see below.</p> <h2>HISTORY</h2>
<p>Bill Joy originated a forerunner of <i>termcap</i> called “ttycap”, dated September 1977, and released in 1BSD (March 1978). It used many of the same function names as the later <i>termcap</i>, such as <i>tgetent</i>, <i>tgetflag</i>, <i>tgetnum</i>, and <i>tgetstr</i>.</p>
<p>A clear descendant, the <i>termlib</i> library, followed in 2BSD (May 1979), adding <i>tgoto</i> and <i>tputs</i>. The former applied at that time only to cursor positioning capabilities, thus the overly specific name. Little changed in 3BSD (late 1979) except the addition of test programs and a <i>termlib</i> man page, which documented the API shown in section “SYNOPSIS” above.</p>
<p>4BSD (November 1980) renamed <i>termlib</i> to <i>termcap</i> and added another test program. The library remained much the same through 4.3BSD (June 1986). 4.4BSD-Lite (June 1994) refactored it, leaving the API unchanged.</p>
<p>Function prototypes were a feature of ANSI C (1989). The library long antedated the standard and thus provided no header file declaring them. Nevertheless, the BSD sources included two different <i>termcap.h</i> header files over time.</p>
<ul> <li>One was used internally by <i><a href="/docs/linux/man/1-jove/">jove</a></i>(1) from 4.3BSD onward. It declared global symbols for the <i>termcap</i> variables that it used.</li> <li>The other appeared in 4.4BSD-Lite Release 2 (June 1995) as part of <i>libedit</i> (also known as the <i>editline</i> library). CSRG source history shows that this was added in mid-1992. The <i>libedit</i> header file was used internally as a convenience for compiling the <i>editline</i> library. It declared function prototypes, but no global variables. NetBSD's <i>termcap</i> library added this header file in mid-1994.</li>
</ul>
<p>Meanwhile, GNU <i>termcap</i> began development in 1990. Its first release (1.0) in 1991 included a <i>termcap.h</i> header file. Its second (1.1) release in September 1992 modified the file to use <i>const</i> for the function prototypes in the header where one would expect parameters to be read-only. BSD <i>termcap</i> did not. The prototype for <i>tputs</i> also differed, but in that instance, it was <i>libedit</i> that differed from BSD <i>termcap</i>.</p>
<p>GNU <i><a href="/docs/linux/man/1-bash/">bash</a></i>(1) has bundled GNU <i>termcap</i> 1.3 since mid-1993 to support its <i><a href="/docs/linux/man/3-readline/">readline</a></i>(3) library, and continues to use it if configured to do so.</p>
<p><i>ncurses</i> 1.8.1 (November 1993) provided a <i>termcap.h</i> file. It reflected influence from GNU <i>termcap</i> and <i><a href="/docs/linux/man/1-emacs/">emacs</a></i>(1) (rather than <i><a href="/docs/linux/man/1-jove/">jove</a></i>(1)), providing the following interface:</p>
<ul> <li>global symbols used by <i>emacs</i>,</li> <li><i>const</i>-qualified function prototypes, and</li> <li>a prototype for <i>tparam</i>, a GNU <i>termcap</i> feature.</li>
</ul>
<p>Later (in mid-1996) the <i>tparam</i> function was removed from <i>ncurses</i>. Any two of the four implementations thus differ, and programs that intend to work with all <i>termcap</i> library interfaces must account for that fact.</p>
<p>X/Open Curses Issue 4, Version 2 (1996), describes these functions, marking them as “TO BE WITHDRAWN”.</p>
<p>X/Open Curses Issue 7 (2009) withdrew the <i>termcap</i> interface (along with the <i>vwprintw</i> and <i>vwscanw</i> functions).</p> <h2>BUGS</h2>
<p>If you call <b>tgetstr</b> to fetch <b>column_address</b> (<b>ch</b>) or any other parameterized string capability, be aware that it is returned in <i>terminfo</i> notation, not the older and not-quite-compatible <i>termcap</i> notation. This does not cause problems if all you do with it is call <b>tgoto</b> or <b>tparm</b>, which both parametrically expand <i>terminfo</i>-style string capabilities as <i>terminfo</i> does. (If <i>ncurses</i> is configured to support <i>termcap,</i> <b>tgoto</b> checks whether the string is <i>terminfo</i>-style by looking for “<b>%p</b>” parameters or “<b>&lt;</b>...<b>&gt;</b>” delays, and invokes a <i>termcap</i>-style parser if the string appears not to use <i>terminfo</i> syntax.)</p>
<p>Because <i>terminfo</i>'s syntax for padding in string capabilities differs from <i>termcap</i>'s, users can be surprised.</p>
<dl> 
<dt>•</dt> 
<dd><b>tputs(&quot;50&quot;)</b> in a <i>terminfo</i> system transmits “50” rather than busy-waiting for 50 milliseconds.</dd>
<dd>However, if <i>ncurses</i> is configured to support <i>termcap</i>, it may also have been configured to support BSD-style padding. In that case, <b>tputs</b> inspects strings passed to it, looking for digits at the beginning of the string.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>tputs(&quot;50&quot;)</b> in a <i>termcap</i> system may busy-wait for 50 milliseconds rather than transmitting “50”.</dd>
</dl>
<p><i>termcap</i> has nothing analogous to <i>terminfo</i>'s <b>set_attributes</b> (<b>sgr</b>) capability. One consequence is that <i>termcap</i> applications assume that “<b>me</b>” (equivalent to <i>terminfo</i>'s <b>exit_attribute_mode</b> (<b>sgr0</b>) capability) does not reset the alternate character set. <i>ncurses</i> inspects the data shared with the <i>termcap</i> interface and modifies it as necessary to accommodate the latter's limitation in this respect.</p> <h2>SEE ALSO</h2>
<p><a href="https://invisible-island.net/ncurses/tctest.html"><i>TCTEST — A Termcap Test Utility</i></a></p>
<p><b>ncurses</b>(3NCURSES), <b>terminfo</b>(3NCURSES), <b><a href="/docs/linux/man/3-putc/">putc</a></b>(3), <b>terminfo_variables</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

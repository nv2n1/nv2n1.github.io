---
title: "terminfo_variables(3)"
name: "terminfo_variables"
section: "3"
letter: "t"
url: "/docs/linux/man/3-terminfo_variables/"
description: "SP, acs_map, boolcodes, boolfnames, boolnames, cur_term, numcodes, numfnames, numnames, strcodes, strfnames, strnames, ttytype – terminfo global variables"
---

<p><b>SP</b>, <b>acs_map</b>, <b>boolcodes</b>, <b>boolfnames</b>, <b>boolnames</b>, <b>cur_term</b>, <b>numcodes</b>, <b>numfnames</b>, <b>numnames</b>, <b>strcodes</b>, <b>strfnames</b>, <b>strnames</b>, <b>ttytype</b> - <i>terminfo</i> global variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
#include &lt;term.h&gt;
chtype acs_map[];
SCREEN * SP;
TERMINAL * cur_term;
char ttytype[];
NCURSES_CONST char * const boolcodes[];
NCURSES_CONST char * const boolfnames[];
NCURSES_CONST char * const boolnames[];
NCURSES_CONST char * const numcodes[];
NCURSES_CONST char * const numfnames[];
NCURSES_CONST char * const numnames[];
NCURSES_CONST char * const strcodes[];
NCURSES_CONST char * const strfnames[];
NCURSES_CONST char * const strnames[];</code></pre><h2>DESCRIPTION</h2>
<p>This page summarizes variables provided by the <i>curses</i> library's lower-level <i>terminfo</i> interface. Locate a more complete description in the <b>terminfo</b>(3NCURSES) manual page.</p>
<p>Depending on <i>ncurses</i>'s build-time configuration, these may be actual variables, or macros (see <b>threads</b>(3NCURSES)) that provide read-only access to <i>curses</i>'s state. In either case, applications should treat them as read-only to avoid confusing the library.</p> <h3>Alternate Character Set Mapping</h3>
<p>After initializing the <i>curses</i> or <i>terminfo</i> interfaces, the <b>acs_map</b> array holds information used to translate cells with the <b>A_ALTCHARSET</b> video attribute into line-drawing characters.</p>
<p>The encoding of the information in this array has changed periodically. Application developers need only know that it is used for the “ACS_” constants in <i>curses.h</i>.</p>
<p>The comparable data for the wide-character library are not exposed as symbols in the API.</p> <h3>Current Terminal Data</h3>
<p>After initializing the <i>curses</i> or <i>terminfo</i> interfaces, <b>cur_term</b> contains data describing the current terminal. It is also updated as a side effect of <b>set_term</b>(3NSES) and <b>delscreen</b>(3NCURSES).</p>
<p>It is possible to save a value of <b>cur_term</b> for subsequent use as a parameter to <b>set_term</b>(3NSES) for switching between screens. Alternatively, one can save the return value from <b>newterm</b>(3NCURSES) or <b>setupterm</b>(3NCURSES) to reuse in <b>set_term</b>(3NSES).</p> <h3><i>terminfo</i> Lookup Tables</h3>
<p>The <b><a href="/docs/linux/man/1-tic/">tic</a></b>(1) and <b><a href="/docs/linux/man/1-infocmp/">infocmp</a></b>(1) programs use lookup tables for the long and short names of <i>terminfo</i> capabilities, as well as the corresponding names for <i>termcap</i> capabilities. These are available to other applications, though the hash tables used by the <i>terminfo</i> and <i>termcap</i> functions are not.</p>
<p><i>terminfo</i> stores capability names in arrays with an “f” (eff) in their names: <b>boolfnames</b>, <b>numfnames</b>, and <b>strfnames</b>. It stores the briefer capability codes in arrays without the “f”: <b>boolnames</b>, <b>numnames</b>, and <b>strnames</b>. The corresponding <i>termcap</i> capability codes are stored in <b>boolcodes</b>, <b>numcodes</b>, and <b>strcodes</b>. <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5) catalogs these.</p> <h3>Terminal Type</h3>
<p>A terminal description begins with one or more terminal names separated by “|” (vertical bars). On initialization of the <i>curses</i> or <i>terminfo</i> interfaces, <b>setupterm</b>(3NCURSES) copies the terminal name to the array <b>ttytype</b>.</p> <h3><i>terminfo</i> Names</h3>
<p>In addition to the variables, <i>term.h</i> also defines a symbol for each <i>terminfo</i> capability name. These are in terms of the symbol <b>CUR</b>, which is defined</p>
 <pre>#define CUR ((TERMTYPE *)(cur_term))-&gt;
</pre> <p>These symbols provide a faster method of accessing <i>terminfo</i> capabilities than using, for example, <b>tigetstr</b>(3NCURSES).</p>
<p>The definition of <b>CUR</b> is implementation-dependent, but each <i>terminfo</i> library defines these names to point into the in-memory description of the current terminal. For example, in <i>ncurses</i>, the expressions <b>tigetstr(&quot;key_dc&quot;)</b> and “<b>CUR Strings[59]</b>” are equivalent.</p> <h3><i>terminfo</i> and <i>curses</i></h3>
<p><b>setupterm</b>(3NCURSES) initializes the lower-level <i>terminfo</i> interface. The higher-level <i>curses</i> interface uses the <i>terminfo</i> interface internally; the symbol <b>SP</b> bridges the <i>curses</i> <i>SCREEN</i> type with the <i>terminfo</i> <i>TERMINAL</i> type.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses does not describe any of these symbols except for <i>cur_term</i>. (The inclusion of <i>cur_term</i> appears to be an oversight, since other comparable low-level information is omitted by X/Open.)</p>
<p>Other implementations may have comparable variables. Some implementations provide the variables in their libraries, but omit them from the header files.</p>
<p>All implementations that provide <i>terminfo</i> interfaces add definitions as described in the “<i>terminfo</i> Names” section above. Most, but not all, base the definition upon the <i>cur_term</i> variable.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>terminfo</b>(3NCURSES), <b>threads</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

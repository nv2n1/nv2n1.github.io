---
title: "term_attrs(3)"
name: "term_attrs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term_attrs/"
description: "baudrate, erasechar, erasewchar, has_ic, has_il, killchar, killwchar, longname, term_attrs, termattrs, termname – get and set terminal attributes with curses"
---

<p><b>baudrate</b>, <b>erasechar</b>, <b>erasewchar</b>, <b>has_ic</b>, <b>has_il</b>, <b>killchar</b>, <b>killwchar</b>, <b>longname</b>, <b>term_attrs</b>, <b>termattrs</b>, <b>termname</b> - get and set terminal attributes with <i>curses</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int baudrate(void);
char erasechar(void);
int erasewchar(wchar_t * wc);
bool has_ic(void);
bool has_il(void);
char killchar(void);
int killwchar(wchar_t * wc);
char * longname(void);
attr_t term_attrs(void);
chtype termattrs(void);
char * termname(void);</code></pre><h2>DESCRIPTION</h2> <h3>baudrate</h3>
<p><b>baudrate</b> returns the line speed of the terminal, an integer value measured in bits per second, for example <b>9600</b>.</p> <h3>erasechar, erasewchar</h3>
<p><b>erasechar</b> returns the terminal's erase character.</p>
<p><b>erasewchar</b> stores the erase character in the location referenced by <i>wc</i>. If no erase character has been defined, it fails and the location referenced by <i>wc</i> is not changed.</p> <h3>has_ic, has_il</h3>
<p><b>has_ic</b> returns <b>TRUE</b> if the terminal has insert- and delete-character capabilities.</p>
<p><b>has_il</b> returns <b>TRUE</b> if the terminal has insert- and delete-line capabilities, or can simulate them using scrolling regions. It might be used to determine whether it would be appropriate to use <b>scrollok</b>(3NCURSES) to turn on scrolling.</p> <h3>killchar, killwchar</h3>
<p><b>killchar</b> returns the terminal's line kill character.</p>
<p><b>killwchar</b> stores the line-kill character in the location referenced by <i>wc</i>. If no line-kill character has been defined, it fails and the location referenced by <i>wc</i> is not changed.</p> <h3>longname</h3>
<p><b>longname</b> returns a pointer to static storage containing a verbose description of the terminal being managed by <i>curses</i>. The maximum length of a verbose description is 128 characters. The storage is populated only after <b>initscr</b>(3NCURSES) or <b>newterm</b>(3NCURSES) is called. This storage is overwritten by each call to <b>newterm</b> and not restored by <b>set_term</b>(3NSES), so its contents should be saved between calls to <b>initscr</b> or <b>newterm</b> if <b>longname</b> is to be used with multiple terminals.</p> <h3>termattrs, term_attrs</h3>
<p>If a given terminal does not support a video attribute that an application program is trying to use, <i>curses</i> may substitute a different video attribute for it. <b>termattrs</b> and <b>term_attrs</b> return a logical “or” of all video attributes supported by the terminal using <b>A_</b> and <b>WA_</b> constants respectively. This information is useful when a <i>curses</i> program needs complete control over the appearance of the screen.</p> <h3>termname</h3>
<p><b>termname</b> returns the terminal name used by <b>setupterm</b>(3NCURSES).</p> <h2>RETURN VALUE</h2>
<p><b>longname</b> and <b>termname</b> return <i>NULL</i> on error.</p>
<p>Functions that return an integer return <b>ERR</b> upon failure and <b>OK</b> upon success.</p> <h2>NOTES</h2>
<p><b>erasewchar</b>, <b>killwchar</b>, and <b>term_attrs</b> are part of <i>ncurses</i>'s wide-character API, and are not available in its non-wide-character configuration.</p>
<p><b>termattrs</b> may be implemented as a macro.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions.</p>
<p>SVr4 describes a successful return value only as “an integer value other than <i>ERR</i>”.</p>
<p>Most versions of <i>curses</i> truncate the string returned by <i>termname</i> to 14 characters.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>longname</i>.</p>
<p>SVr2 (1984) added <i>baudrate</i>, <i>erasechar</i>, <i>killchar</i>, <i>has_ic</i>, and <i>has_il</i>.</p>
<p>SVr3 (1987) supplied <i>termname</i>. Later that year, SVr3.1 brought <i>termattrs</i>.</p>
<p>X/Open Curses Issue 4 (1995) specified <i>erasewchar</i>, <i>killwchar</i>, and <i>term_attrs</i>.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>outopts</b>(3NCURSES)</p>

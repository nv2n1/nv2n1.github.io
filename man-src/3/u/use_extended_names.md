---
title: "use_extended_names(3)"
name: "use_extended_names"
section: "3"
letter: "u"
url: "/docs/linux/man/3-use_extended_names/"
description: "curses_version, use_extended_names – miscellaneous ncurses extensions"
---

<p><b>curses_version</b>, <b>use_extended_names</b> - miscellaneous <i>ncurses</i> extensions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
const char * curses_version(void);
int use_extended_names(bool bf);</code></pre><h2>DESCRIPTION</h2>
<p>These <i>ncurses</i> extensions to the <i>curses</i> library do not fit easily into other functional categories.</p> <h3>curses_version</h3>
<p><b>curses_version</b> returns a pointer to a string containing the library's name and version number, including its patch level, for example “ncurses 6.5.20240720”.</p> <h3>use_extended_names</h3>
<p><b>use_extended_names</b> configures whether the library recognizes user-defined or nonstandard <i>terminfo</i> capability names that may be compiled into terminal type descriptions via the <b>terminfo</b>(3NCURSES) or <b>termcap</b>(3NCURSES) interfaces. Normally these names are available for use, since the essential decision is made through use of <b><a href="/docs/linux/man/1-tic/">tic</a></b>(1)'s <b>-x</b> option to include such extensions in terminal type descriptions. <b>use_extended_names(FALSE)</b> prevents <i>ncurses</i> from recognizing these capabilities to ensure compatibility with other implementations of <i>curses</i>.</p> <h2>RETURN VALUE</h2>
<p><b>curses_version</b> returns a constant string.</p>
<p><b>use_extended_names</b> returns the previous state of extended capability name recognition, allowing you to save this property and restore it.</p> <h2>NOTES</h2>
<p>The pointer returned by <b>curses_version</b> corresponds to statically allocated memory; do not attempt to <i><a href="/docs/linux/man/3-free/">free</a></i>(3) it.</p> <h2>EXTENSIONS</h2>
<p>These functions are <i>ncurses</i> extensions, and are not found in SVr4 <i>curses</i>, 4.4BSD <i>curses</i>, or any other previous <i>curses</i> implementation.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>NetBSD 9 added a <i>curses_version</i> function that intentionally returns a string devoid of version information.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><i>ncurses</i> offers several other extensions to the X/Open Curses API.</p>
<p><b>getch</b>(3NCURSES), <b>inopts</b>(3NCURSES), <b>mouse</b>(3NCURSES), <b>print</b>(3NCURSES), <b>util</b>(3NCURSES), <b>default_colors</b>(3NCURSES), <b>define_key</b>(3NCURSES), <b>keybound</b>(3NCURSES), <b>keyok</b>(3NCURSES), <b>new_pair</b>(3NCURSES), <b>resizeterm</b>(3NCURSES), <b>wresize</b>(3NCURSES)</p>

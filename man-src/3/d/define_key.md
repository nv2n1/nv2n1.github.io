---
title: "define_key(3)"
name: "define_key"
section: "3"
letter: "d"
url: "/docs/linux/man/3-define_key/"
description: "define_key – define a curses function key code"
---

<p><b>define_key</b> - define a <i>curses</i> function key code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int define_key(const char * definition, int key-code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>define_key</b> <i>ncurses</i> extension permits a <i>curses</i> application to <i>bind</i> a string <i>definition</i> to the function key <i>key-code</i> returned by <b>wgetch</b>(3NCURSES) (wide-character API users: <b>wget_wch</b>(3NCURSES)) when <b>keypad</b>(3NCURSES) is enabled in a window and a function key is pressed. <i>ncurses</i> interprets such a binding as it does those in the <i>terminfo</i> database entry for the terminal type.</p>
<p>A <i>definition</i> of <i>NULL</i> removes any existing binding from <i>key-code</i>. Similarly, a non-positive <i>key-code</i> removes an existing binding for <i>definition</i>, if any.</p> <h2>RETURN VALUE</h2>
<p><b>define_key</b> returns <b>ERR</b> if</p>
<ul> <li><i>definition</i> is <i>NULL</i> and <i>key-code</i> is nonpositive, or</li> <li>insufficient memory is available to bind <i>definition</i> to <i>key-code</i>.</li>
</ul>
<p>Otherwise, <b>define_key</b> returns <b>OK</b>.</p> <h2>EXTENSIONS</h2>
<p><b>define_key</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>NetBSD <i>curses</i> since 2.0 (2004) supports <i>define_key</i>.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>keybound</b>(3NCURSES), <b>keyok</b>(3NCURSES), <b>key_defined</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

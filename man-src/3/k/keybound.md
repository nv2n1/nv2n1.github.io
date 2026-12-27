---
title: "keybound(3)"
name: "keybound"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keybound/"
description: "keybound – get definition of a curses function key code"
---

<p><b>keybound</b> - get definition of a <i>curses</i> function key code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
char * keybound(int key-code, int count);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>keybound</b> <i>ncurses</i> extension permits a <i>curses</i> application to obtain the value of the string <i>bound</i> to the function key <i>key-code</i>; see <b>wgetch</b>(3NCURSES) (wide-character API users: <b>wget_wch</b>(3NCURSES)). By default, such bindings are string capabilities from the <i>terminfo</i> database entry corresponding to the terminal type. The application can non-destructively and repeatedly override such definitions with <b>define_key</b>(3NCURSES), as if by pushing new definitions onto a stack. The <i>count</i> parameter accesses the <i>n</i>th most recently defined binding; <b>0</b> selects the binding that is used on input.</p> <h2>RETURN VALUE</h2>
<p>If <i>key-code</i> corresponds to a function key defined by the application or the terminal type in use, <b>keybound</b> allocates and returns a string that must be freed by the application. <b>keybound</b> returns <i>NULL</i> if <i>key-code</i> is not positive or if it does not correspond to a key code definition.</p> <h2>EXTENSIONS</h2>
<p><b>keybound</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>define_key</b>(3NCURSES), <b>keyok</b>(3NCURSES), <b>key_defined</b>(3NCURSES), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>

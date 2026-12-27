---
title: "key_defined(3)"
name: "key_defined"
section: "3"
letter: "k"
url: "/docs/linux/man/3-key_defined/"
description: "key_defined – obtain key code for an ncurses function key definition"
---

<p><b>key_defined</b> - obtain key code for an <i>ncurses</i> function key definition</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int key_defined(const char * definition);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>key_defined</b> <i>ncurses</i> extension permits a <i>curses</i> application to determine the function key code, if any, to which the string <i>definition</i> is bound.</p> <h2>RETURN VALUE</h2>
<p><b>key_defined</b> returns the first key code to which <i>definition</i> is bound if any exists. If none does, it returns <b>0</b>. If <i>definition</i> is a prefix of another bound definition, <b>key_defined</b> returns <b>-1</b>.</p> <h2>EXTENSIONS</h2>
<p><b>key_defined</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>define_key</b>(3NCURSES), <b>keybound</b>(3NCURSES), <b>keyok</b>(3NCURSES)</p>

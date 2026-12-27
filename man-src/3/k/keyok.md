---
title: "keyok(3)"
name: "keyok"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyok/"
description: "keyok – enable or disable an ncurses function key code"
---

<p><b>keyok</b> - enable or disable an <i>ncurses</i> function key code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int keyok(int key-code, bool bf);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>keyok</b> <i>ncurses</i> extension permits a <i>curses</i> application to disable a function key <i>key-code</i> returned by <b>wgetch</b>(3NCURSES) (wide-character API users: <b>wget_wch</b>(3NCURSES)). Key codes that have been disabled can be re-enabled. <i>bf</i> selects the desired enablement status. This operation is more fine-grained than calling <b>keypad</b>(3NCURSES), which affects <i>all</i> function keys.</p> <h2>RETURN VALUE</h2>
<p><b>keyok</b> returns <b>ERR</b> if</p>
<ul> <li><i>key-code</i> is nonpositive,</li> <li><i>key-code</i> is not a recognized value, or</li> <li>enablement of <i>key-code</i> is already in the desired state.</li>
</ul>
<p>Otherwise, <b>keyok</b> returns <b>OK</b>.</p> <h2>EXTENSIONS</h2>
<p><b>keyok</b> is an <i>ncurses</i> extension.</p> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>NetBSD <i>curses</i> since 2.0 (2004) supports <i>keyok</i>.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>define_key</b>(3NCURSES), <b>keybound</b>(3NCURSES), <b>keyok</b>(3NCURSES), <b>key_defined</b>(3NCURSES)</p>

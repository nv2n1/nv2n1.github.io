---
title: "notcurses_util(3)"
name: "notcurses_util"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_util/"
description: "notcurses_util – portable utility functions"
---

<p>notcurses_util – portable utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
char* notcurses_accountname(void);
char* notcurses_hostname(void);
char* notcurses_osversion(void);</code></pre><h2>DESCRIPTION</h2>
<p>Notcurses provides some utility functions, usually to abstract away platform-dependent differences.</p>
<p><b>notcurses_accountname</b> returns a heap-allocated copy of the account name under which the program is running. <b>notcurses_hostname</b> returns a heap-allocated copy of the local host name. <b>notcurses_osversion</b> returns a heap-allocated human-readable representation of the operating system and its version.</p>  <h2>RETURN VALUES</h2>
<p>All functions return <b></b><b><i>NULL</i></b><b></b> on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hostname/">hostname</a>(1)</b>, <b>notcurses(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>

---
title: "clear_console(1)"
name: "clear_console"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clear_console/"
description: "clear_console – clear the console"
---

<p><b>clear_console</b> - clear the console</p> <h2>SYNOPSIS</h2>
<pre><code>clear_console</code></pre><h2>DESCRIPTION</h2>
<p><b>clear_console</b> clears your console if this is possible. It looks in the environment for the terminal type and then in the <b>terminfo</b> database to figure out how to clear the screen. To clear the buffer, it then changes the foreground virtual terminal to another terminal and then back to the original terminal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clear/">clear</a></b>(1), <b><a href="/docs/linux/man/1-chvt/">chvt</a></b>(1)</p>

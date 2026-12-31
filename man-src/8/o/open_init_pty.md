---
title: "open_init_pty(8)"
name: "open_init_pty"
section: "8"
letter: "o"
url: "/docs/linux/man/8-open_init_pty/"
description: "open_init_pty – run an program under a pseudo terminal"
---

<p>open_init_pty – run an program under a pseudo terminal</p> <h2>SYNOPSIS</h2>
<pre><code>open_init_pty SCRIPT [[ARGS]...]</code></pre><h2>DESCRIPTION</h2>
<p>Run a program under a pseudo terminal. This is used by <b>run_init</b> to run actually run the program after setting up the proper context. This program acquires a new Pseudo terminal, forks a child process that binds to the pseudo terminal, and then sits around and connects the physical terminal it was invoked upon with the pseudo terminal, passing keyboard input into to the child process, and passing the output of the child process to the physical terminal.</p>
<p>It sets up the pseudo terminal properly based on the physical terminal attributes, and then sets the user's terminal to RAW mode, taking care to reset it on exit.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Manoj Srivastava &lt;srivasta@debian.org&gt;, for the Debian GNU/Linux system.</p>

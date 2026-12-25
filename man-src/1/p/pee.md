---

title: "pee(1)"
name: "pee"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pee/"
description: "pee – tee standard input to pipes"
---

<p>pee – tee standard input to pipes</p> <h2>SYNOPSIS</h2>
<pre><code>pee [--[no-]ignore-sigpipe] [--[no-]ignore-write-errors]
    [["command"...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pee</b> is like <b>tee</b> but for pipes. Each command is run and fed a copy of the standard input. The output of all commands is sent to stdout.</p>
<p>Note that while this is similar to <b>tee</b>, a copy of the input is not sent to stdout, like tee does. If that is desired, use <b>pee cat ...</b></p> <h2>OPTIONS</h2>
<p><b>--ignore-sigpipe</b>, <b>--no-ignore-sigpipe</b></p>
<p>Do (not) ignore SIGPIPE. Any command started by <b>pee</b> might cause a SIGPIPE when it exists. If you ignore SIGPIPE, you probably also want to ignore write errors (see below). Ignoring SIGPIPE is the default behaviour.</p>
<p><b>--ignore-write-errors</b>, <b>--no-ignore-write-errors</b></p>
<p>Do (not) ignore write errors. When a command started by <b>pee</b> is no more accepting data via the pipe between itself and <b>pee</b>, a write error occurs in <b>pee</b>. If this error is not ignored, <b>pee</b> is going to terminate all child processes and exists. Ignoring write errors is the default behaviour.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tee/">tee</a></b>(1), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Miek Gieben</p>

---

title: "pmlock(1)"
name: "pmlock"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlock/"
description: "pmlock – simple file-based mutex"
---

<p><b>pmlock</b> - simple file-based mutex</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlock [-i ident] [-v] file</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlock</b> attempts to acquire an exclusive lock by creating a zero-sized <i>file</i> with a mode of 0.</p>
<p>The <i>-i</i> option changes the behaviour to write <i>ident</i> into <i>file</i>, followed by a newline and the file mode is 0444. <i>ident</i> is an arbitrary string, but by convention it is the process id of the locker followed by the name or identification of the locker command or script.</p>
<p>The exit status is 0 for success, 1 for failure.</p>
<p>To release the lock, remove <i>file</i> with <b><a href="/docs/linux/man/1-rm/">rm</a></b>(1) or <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2).</p>
<p>In the event of a failure, the <b>-v</b> option produces an explanatory message on <i>stderr</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rm/">rm</a></b>(1) and <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2).</p>

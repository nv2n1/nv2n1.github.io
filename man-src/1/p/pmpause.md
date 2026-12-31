---

title: "pmpause(1)"
name: "pmpause"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmpause/"
description: "pmpause, pmsleep – portable subsecond-capable sleep"
---

<p><b>pmpause</b>, <b>pmsleep</b> - portable subsecond-capable sleep</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmpause [-w where]
$PCP_BINADM_DIR/pmsleep [-w where] interval</code></pre><h2>DESCRIPTION</h2>
<p><b>pmpause</b> sleeps indefinitely, until interrupted by SIGKILL.</p>
<p><b>pmsleep</b> sleeps for the specified <i>interval</i>. The <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for <b>-t,</b> and in the simplest form may be an unsigned integer or floating point constant (the implied units in this case are seconds).</p>
<p>The <b>-w</b> option is provided to allow annotation of scripts with multiple uses of <b>pmpause</b> and/or <b>pmsleep</b> to identify a particular use in the process's arguments, e.g. as visible to <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).</p> <h2>DIAGNOSTICS</h2>
<p>The exit status is 0 for success, or 1 for a malformed command line. If the underlying <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) system call fails, an errno is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sleep/">sleep</a></b>(1), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2) and <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2).</p>

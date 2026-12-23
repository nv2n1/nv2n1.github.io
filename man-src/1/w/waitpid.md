---
title: "waitpid(1)"
name: "waitpid"
section: "1"
letter: "w"
url: "/docs/linux/man/1-waitpid/"
description: "waitpid – utility to wait for arbitrary processes"
---

<p>waitpid – utility to wait for arbitrary processes</p> <h2>SYNOPSIS</h2>
<pre><code>waitpid [-v] [--timeout|-t seconds]
    PID[:inode]...</code></pre><h2>DESCRIPTION</h2>
<p><b>waitpid</b> is a simple command to wait for arbitrary non-child processes.</p>
<p>It exits after all processes whose PIDs have been passed as arguments have exited.</p>
<p>Optionally, a process can be addressed with the format <i>PID:inode</i>. The <i>inode</i> identifies the unique process’s file descriptor. To retrieve a process’s inode number you can use the <b><a href="/docs/linux/man/1-getino/">getino</a></b>(1) utility.</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be more verbose.</p>
<p><b>-t</b>, <b>--timeout</b> <i>seconds</i></p>
<p>Maximum wait time.</p>
<p><b>-e</b>, <b>--exited</b></p>
<p>Don’t error on already exited PIDs.</p>
<p><b>-c</b>, <b>--count</b> <i>count</i></p>
<p>Number of process exits to wait for.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>waitpid</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>unspecified failure</p>
<p><b>2</b></p>
<p>system does not provide necessary functionality</p>
<p><b>3</b></p>
<p>timeout expired</p> <h2>AUTHORS</h2>
<p><i>Thomas Weißschuh</i> &lt;thomas@t-8ch.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) <b>wait</b>(1P) <b><a href="/docs/linux/man/1-getino/">getino</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>waitpid</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

---
title: "pwait(1)"
name: "pwait"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwait/"
description: "pwait – wait for processes to terminate"
---

<p><code>pwait</code> – wait for processes to terminate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwait</code></td> <td>[<code>-v</code>] [<code>-c</code>] <var>pid ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pwait</code> waits until each of the given processes has terminated.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print the exit status when each process terminates.</dd> 
<dt><code>-c</code></dt> 
<dd>Return 111 if any process exited non-successfully.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>pwait</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>Invalid pids elicit a warning message but are otherwise ignored.</p> <h2>ERRORS</h2>
<p>Check these prerequisites if you see this error:</p> <pre>binding sk_nl error: Operation not permitted</pre> <p><code>pwait</code> requires special permissions to run, either root or the Linux <code>CAP_NET_ADMIN</code> capability.</p>
<p><code>pwait</code> only works on Linux kernels with the kernel options</p> <pre>CONFIG_CONNECTOR=y
CONFIG_PROC_EVENTS=y</pre> <h2>SEE ALSO</h2>
<p>extrace(1), <a href="/docs/linux/man/1-kill/">kill</a>(1), <a href="/docs/linux/man/1-pkill/">pkill</a>(1), <a href="/docs/linux/man/1-ps/">ps</a>(1), <a href="/docs/linux/man/1-wait/">wait</a>(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p>
<p>Built upon code from FreeBSD <code>pwait</code> written by Jilles Tjoelker.</p> <h2>LICENSE</h2>
<p><code>pwait</code> is licensed under the terms of the GPLv2.</p>

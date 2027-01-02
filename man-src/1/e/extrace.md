---
title: "extrace(1)"
name: "extrace"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extrace/"
description: "extrace – trace exec() calls system-wide"
---

<p><code>extrace</code> – trace exec() calls system-wide</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>extrace</code></td> <td>[<code>-deflqtu</code>] [<code>-o</code> <var>file</var>] [<code>-p</code> <var>pid</var> | <var>cmd ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>extrace</code> traces all program executions occurring on a system.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Print the current working directory of the new process.</dd> 
<dt><code>-e</code></dt> 
<dd>Print environment of process, or ‘<code>-</code>’ if unreadable.</dd> 
<dt><code>-f</code></dt> 
<dd>Generate flat output without indentation. By default, the line indentation reflects the process hierarchy.</dd> 
<dt><code>-l</code></dt> 
<dd>Resolve full path of the executable. By default, <code>argv[0]</code> is shown.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress printing of <a href="/docs/linux/man/3-exec/">exec</a>(3) arguments.</dd> 
<dt><code>-t</code></dt> 
<dd>Also display process exit status and duration.</dd> 
<dt><code>-u</code></dt> 
<dd>Also display the user running the process.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Redirect trace output to <var>file</var>.</dd> 
<dt><code>-p</code> <var>pid</var></dt> 
<dd>Only trace <a href="/docs/linux/man/3-exec/">exec</a>(3) calls descendant of <var>pid</var>.</dd> 
<dt><var>cmd ...</var></dt> 
<dd>Run <var>cmd ...</var> and only trace descendants of this command. <p>By default, all <a href="/docs/linux/man/3-exec/">exec</a>(3) calls are traced globally.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>extrace</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>ERRORS</h2>
<p>Check these prerequisites if you see this error:</p> <pre>binding sk_nl error: Operation not permitted</pre> <p><code>extrace</code> requires special permissions to run, either root or the Linux <code>CAP_NET_ADMIN</code> capability.</p>
<p><code>extrace</code> only works on Linux kernels with the kernel options</p> <pre>CONFIG_CONNECTOR=y
CONFIG_PROC_EVENTS=y</pre> <h2>SEE ALSO</h2>
<p>fatrace(1), <a href="/docs/linux/man/1-ps/">ps</a>(1), pwait(1), <a href="/docs/linux/man/1-strace/">strace</a>(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p>
<p>May contain traces of code from Guillaume Thouvenin, Matt Helsley, and Sebastian Krahmer.</p> <h2>BUGS</h2>
<p>While process tracing is exact, looking up all information is inherently sensitive to race conditions. In doubt, you can only trust the PID was written correctly.</p> <h2>LICENSE</h2>
<p><code>extrace</code> is licensed under the terms of the GPLv2.</p>

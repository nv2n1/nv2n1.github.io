---
title: "rrenice(1)"
name: "rrenice"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrenice/"
description: "pslist – control processes and their descendants"
---

<p><code>pslist</code> – control processes and their descendants</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pslist</code></td> <td>[<var>pid/name...</var>]</td> </tr>
</table><table> <tr> <td><code>pslist</code></td> <td><var>-h</var> | <var>--help</var></td> </tr>
</table><table> <tr> <td><code>pslist</code></td> <td><var>-v</var> | <var>--version</var></td> </tr>
</table><table> <tr> <td><code>rkill</code></td> <td>[<code>-SIG</code>] <var>pid/name...</var></td> </tr>
</table><table> <tr> <td><code>rrenice</code></td> <td><var>[+/-]pri</var> <var>pid/name...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pslist</code> utility examines the list of current processes to find a specified process and all its descendants. A process may be specified either by name or by process ID. If no arguments are given, <code>pslist</code> displays a list of the whole process tree. For each process specified on the command line, <code>pslist</code> outputs a line containing the process ID, the command name, and the PIDs of all the descendants (and their descendants, etc.).</p>
<p>When invoked as <code>rkill</code>, this utility does not display information about the processes, but sends them all a signal instead. If not specified on the command line, a terminate (SIGTERM) signal is sent.</p>
<p>When invoked as <code>rrenice</code>, this utility does not display information about the processes, but attempts to set their nice value instead.</p> <h2>RETURN VALUES</h2>
<p>The <code>pslist</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pgrep/">pgrep</a>(1), <a href="/docs/linux/man/1-pkill/">pkill</a>(1)</p> <h2>HISTORY</h2>
<p>The <code>pslist</code> utility was written by Peter Pentchev in 2000.</p> <h2>AUTHORS</h2>
<p>Peter Penchev ⟨roam@ringlet.net⟩</p>

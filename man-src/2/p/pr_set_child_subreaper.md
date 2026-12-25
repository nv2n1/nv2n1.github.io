---
title: "PR_SET_CHILD_SUBREAPER(2)"
name: "pr_set_child_subreaper"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_child_subreaper/"
description: "pr_set_child_subreaper – set/unset the \"child subreaper\" attribute of the calling process"
---

<p>PR_SET_CHILD_SUBREAPER – set/unset the &quot;child subreaper&quot; attribute of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_CHILD_SUBREAPER, long set);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>set</i> is nonzero, set the &quot;child subreaper&quot; attribute of the calling process; if <i>set</i> is zero, unset the attribute.</p>
<p>A subreaper fulfills the role of <b><a href="/docs/linux/man/1-init/">init</a></b>(1) for its descendant processes. When a process becomes orphaned (i.e., its immediate parent terminates), then that process will be reparented to the nearest still living ancestor subreaper. Subsequently, calls to <b><a href="/docs/linux/man/2-getppid/">getppid</a></b>(2) in the orphaned process will now return the PID of the subreaper process, and when the orphan terminates, it is the subreaper process that will receive a <b>SIGCHLD</b> signal and will be able to <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) on the process to discover its termination status.</p>
<p>The setting of the &quot;child subreaper&quot; attribute is not inherited by children created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). The setting is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>Establishing a subreaper process is useful in session management frameworks where a hierarchical group of processes is managed by a subreaper process that needs to be informed when one of the processes—for example, a double-forked daemon—terminates (perhaps so that it can restart that process). Some <b><a href="/docs/linux/man/1-init/">init</a></b>(1) frameworks (e.g., <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)) employ a subreaper process for similar reasons.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_child_subreaper/">PR_GET_CHILD_SUBREAPER</a></b>(2const)</p>

---
title: "PR_SET_DUMPABLE(2)"
name: "pr_set_dumpable"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_dumpable/"
description: "pr_set_dumpable – set the \"dumpable\" attribute of the calling process"
---

<p>PR_SET_DUMPABLE – set the &quot;dumpable&quot; attribute of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_DUMPABLE, long dumpable);</code></pre><h2>DESCRIPTION</h2>
<p>Set the state of the &quot;dumpable&quot; attribute, which determines whether core dumps are produced for the calling process upon delivery of a signal whose default behavior is to produce a core dump.</p>
<p><i>dumpable</i> must be either <b>0L</b> (<b>SUID_DUMP_DISABLE</b>, process is not dumpable) or <b>1L</b> (<b>SUID_DUMP_USER</b>, process is dumpable).</p>
<p>Normally, the &quot;dumpable&quot; attribute is set to 1. However, it is reset to the current value contained in the file <i>/proc/sys/fs/suid_dumpable</i> (which by default has the value 0), in the following circumstances:</p>
<dl> 
<dt>•</dt> 
<dd>The process's effective user or group ID is changed.</dd> 
<dt>•</dt> 
<dd>The process's filesystem user or group ID is changed (see <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>The process executes (<b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)) a set-user-ID or set-group-ID program, resulting in a change of either the effective user ID or the effective group ID.</dd> 
<dt>•</dt> 
<dd>The process executes (<b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)) a program that has file capabilities (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)), but only if the permitted capabilities gained exceed those already permitted for the process.</dd>
</dl>
<p>Processes that are not dumpable can not be attached via <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) <b>PTRACE_ATTACH</b>; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) for further details.</p>
<p>If a process is not dumpable, the ownership of files in the process's <i>/proc/</i>pid directory is affected as described in <b><a href="/docs/linux/man/5-proc_pid/">proc_pid</a></b>(5).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>arg2</i> is neither <b>SUID_DUMP_DISABLE</b> nor <b>SUID_DUMP_USER</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/fs/suid_dumpable</i></dt> 
 
<dt><i>/proc/</i>pid<i>/</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.3.20.</p>
<p>Between Linux 2.6.13 and Linux 2.6.17, the value <b>2L</b> was also permitted, which caused any binary which normally would not be dumped to be dumped readable by root only; for security reasons, this feature has been removed. (See also the description of <i>/proc/sys/fs/suid_dumpable</i> in <b><a href="/docs/linux/man/5-proc_sys_fs/">proc_sys_fs</a></b>(5).)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_dumpable/">PR_SET_DUMPABLE</a></b>(2const)</p>

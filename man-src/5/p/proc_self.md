---
title: "proc_self(5)"
name: "proc_self"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_self/"
description: "/proc/pid/, /proc/self/ – process information"
---

<p>/proc/pid/, /proc/self/ – process information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/</i></dt> 
<dd>There is a numerical subdirectory for each running process; the subdirectory is named by the process ID. Each <i>/proc/</i>pid subdirectory contains the pseudo-files and directories described below.</dd>
<dd>The files inside each <i>/proc/</i>pid directory are normally owned by the effective user and effective group ID of the process. However, as a security measure, the ownership is made <i>root:root</i> if the process's &quot;dumpable&quot; attribute is set to a value other than 1.</dd> 
 
<dd>Before Linux 4.11, <i>root:root</i> meant the &quot;global&quot; root user ID and group ID (i.e., UID 0 and GID 0 in the initial user namespace). Since Linux 4.11, if when the last time the process called <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), it was in a noninitial user namespace that has a valid mapping for user (group) ID 0 inside the namespace, then the user (group) ownership of the files under <i>/proc/</i>pid is instead made the same as the root user (group) ID of the namespace. This means that inside a container, things work as expected for the container &quot;root&quot; user.</dd> 
 
<dd>The process's &quot;dumpable&quot; attribute may change for the following reasons:</dd></dl> <dl> 
<dt>•</dt> 
<dd>The attribute was explicitly set via the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_DUMPABLE</b> operation.</dd> 
<dt>•</dt> 
<dd>The attribute was reset to the value in the file <i>/proc/sys/fs/suid_dumpable</i> (described below), for the reasons described in <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2).</dd>
<dd>Resetting the &quot;dumpable&quot; attribute to 1 reverts the ownership of the <i>/proc/</i>pid<i>/*</i> files to the process's effective UID and GID. Note, however, that if the effective UID or GID is subsequently modified, then the &quot;dumpable&quot; attribute may be reset, as described in <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2). Therefore, it may be desirable to reset the &quot;dumpable&quot; attribute <i>after</i> making any desired changes to the process's effective UID or GID.</dd> 
 
<dd>See also:</dd></dl> <dl> 
<dt><b><a href="/docs/linux/man/5-proc_pid_attr/">proc_pid_attr</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_autogroup/">proc_pid_autogroup</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_auxv/">proc_pid_auxv</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_cgroup/">proc_pid_cgroup</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_clear_refs/">proc_pid_clear_refs</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_cmdline/">proc_pid_cmdline</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_comm/">proc_pid_comm</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_coredump_filter/">proc_pid_coredump_filter</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_cpuset/">proc_pid_cpuset</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_cwd/">proc_pid_cwd</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_environ/">proc_pid_environ</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_exe/">proc_pid_exe</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_fd/">proc_pid_fd</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_fdinfo/">proc_pid_fdinfo</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_gid_map/">proc_pid_gid_map</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_io/">proc_pid_io</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_limits/">proc_pid_limits</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_map_files/">proc_pid_map_files</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_maps/">proc_pid_maps</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_mem/">proc_pid_mem</a></b>(5)</dt> 
 
<dt><b><a href="/docs/linux/man/5-proc_pid_mountinfo/">proc_pid_mountinfo</a></b>(5)</dt> 
 
<dt><b>proc_pid_mounts</b>(5)</dt> 
 
<dt><b>proc_pid_mountstats</b>(5)</dt> 
 
<dt><b>proc_pid_net</b>(5)</dt> 
 
<dt><b>proc_pid_ns</b>(5)</dt> 
 
<dt><b>proc_pid_numa_maps</b>(5)</dt> 
 
<dt><b>proc_pid_oom_adj</b>(5)</dt> 
 
<dt><b>proc_pid_oom_score</b>(5)</dt> 
 
<dt><b>proc_pid_oom_score_adj</b>(5)</dt> 
 
<dt><b>proc_pid_pagemap</b>(5)</dt> 
 
<dt><b>proc_pid_personality</b>(5)</dt> 
 
<dt><b>proc_pid_projid_map</b>(5)</dt> 
 
<dt><b>proc_pid_root</b>(5)</dt> 
 
<dt><b>proc_pid_seccomp</b>(5)</dt> 
 
<dt><b>proc_pid_setgroups</b>(5)</dt> 
 
<dt><b>proc_pid_smaps</b>(5)</dt> 
 
<dt><b>proc_pid_stack</b>(5)</dt> 
 
<dt><b>proc_pid_stat</b>(5)</dt> 
 
<dt><b>proc_pid_statm</b>(5)</dt> 
 
<dt><b>proc_pid_status</b>(5)</dt> 
 
<dt><b>proc_pid_syscall</b>(5)</dt> 
 
<dt><b>proc_pid_task</b>(5)</dt> 
 
<dt><b>proc_pid_timers</b>(5)</dt> 
 
<dt><b>proc_pid_timerslack_ns</b>(5)</dt> 
 
<dt><b>proc_pid_uid_map</b>(5)</dt> 
 
<dt><b>proc_pid_wchan</b>(5)</dt> 

</dl> <dl> 
<dt><i>/proc/self/</i></dt> 
<dd>This directory refers to the process accessing the <i>/proc</i> filesystem, and is identical to the <i>/proc</i> directory named by the process ID of the same process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

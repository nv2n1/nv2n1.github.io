---
title: "proc(5)"
name: "proc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc/"
description: "proc – process information, system information, and sysctl pseudo-filesystem"
---

<p>proc – process information, system information, and sysctl pseudo-filesystem</p> <h2>DESCRIPTION</h2>
<p>The <b>proc</b> filesystem is a pseudo-filesystem which provides an interface to kernel data structures. It is commonly mounted at <i>/proc</i>. Typically, it is mounted automatically by the system, but it can also be mounted manually using a command such as:</p>

<pre>mount -t proc proc /proc
</pre><p>Most of the files in the <b>proc</b> filesystem are read-only, but some files are writable, allowing kernel variables to be changed.</p> <h3>Mount options</h3>
<p>The <b>proc</b> filesystem supports the following mount options:</p>
<dl> 
<dt><b>hidepid=</b><i>n</i> (since Linux 3.3)</dt> 
<dd>This option controls who can access the information in <i>/proc/</i>pid directories. The argument, <i>n</i>, is one of the following values:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Everybody may access all <i>/proc/</i>pid directories. This is the traditional behavior, and the default if this mount option is not specified.</dd> 
<dt>1</dt> 
<dd>Users may not access files and subdirectories inside any <i>/proc/</i>pid directories but their own (the <i>/proc/</i>pid directories themselves remain visible). Sensitive files such as <i>/proc/</i>pid<i>/cmdline</i> and <i>/proc/</i>pid<i>/status</i> are now protected against other users. This makes it impossible to learn whether any user is running a specific program (so long as the program doesn't otherwise reveal itself by its behavior).</dd> 
<dt>2</dt> 
<dd>As for mode 1, but in addition the <i>/proc/</i>pid directories belonging to other users become invisible. This means that <i>/proc/</i>pid entries can no longer be used to discover the PIDs on the system. This doesn't hide the fact that a process with a specific PID value exists (it can be learned by other means, for example, by &quot;kill -0 $PID&quot;), but it hides a process's UID and GID, which could otherwise be learned by employing <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) on a <i>/proc/</i>pid directory. This greatly complicates an attacker's task of gathering information about running processes (e.g., discovering whether some daemon is running with elevated privileges, whether another user is running some sensitive program, whether other users are running any program at all, and so on).</dd> 
<dt><b>gid=</b><i>gid</i> (since Linux 3.3)</dt> 
<dd>Specifies the ID of a group whose members are authorized to learn process information otherwise prohibited by <b>hidepid</b> (i.e., users in this group behave as though <i>/proc</i> was mounted with <i>hidepid=0</i>). This group should be used instead of approaches such as putting nonroot users into the <b><a href="/docs/linux/man/5-sudoers/">sudoers</a></b>(5) file.</dd>
</dl> <dl> 
<dt><b>subset=pid</b> (since Linux 5.8)</dt> 
<dd>Show only the specified subset of procfs, hiding all top level files and directories in the procfs that are not related to tasks.</dd>
</dl> <h3>Overview</h3>
<p>Underneath <i>/proc</i>, there are the following general groups of files and subdirectories:</p>
<dl> 
<dt><i>/proc/</i>pid subdirectories</dt> 
<dd>See <b>proc_pid</b>(5).</dd>
</dl>
<dl> 
 
<dd>Each one of these subdirectories contains files and subdirectories exposing information about the process with the corresponding process ID.</dd> 
 
<dd>Underneath each of the <i>/proc/</i>pid directories, a <i>task</i> subdirectory contains subdirectories of the form <i>task/</i>tid, which contain corresponding information about each of the threads in the process, where <i>tid</i> is the kernel thread ID of the thread.</dd> 
 
<dd>The <i>/proc/</i>pid subdirectories are visible when iterating through <i>/proc</i> with <b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2) (and thus are visible when one uses <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) to view the contents of <i>/proc</i>).</dd>
</dl>
<dl> 
<dt><i>/proc/</i>tid subdirectories</dt> 
<dd>See <b>proc_tid</b>(5).</dd>
</dl>
<dl> 
 
<dd>Each one of these subdirectories contains files and subdirectories exposing information about the thread with the corresponding thread ID. The contents of these directories are the same as the corresponding <i>/proc/</i>pid<i>/task/</i>tid directories.</dd> 
 
<dd>The <i>/proc/</i>tid subdirectories are <i>not</i> visible when iterating through <i>/proc</i> with <b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2) (and thus are <i>not</i> visible when one uses <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) to view the contents of <i>/proc</i>).</dd>
</dl>
<dl> 
<dt><i>/proc/self</i></dt> 
<dd>See <b>proc_self</b>(5).</dd>
</dl>
<dl> 
 
<dd>When a process accesses this magic symbolic link, it resolves to the process's own <i>/proc/</i>pid directory.</dd>
</dl>
<dl> 
<dt><i>/proc/thread-self</i></dt> 
<dd>See <b>proc_thread-self</b>(5).</dd>
</dl>
<dl> 
 
<dd>When a thread accesses this magic symbolic link, it resolves to the process's own <i>/proc/self/task/</i>tid directory.</dd>
</dl>
<dl> 
<dt><i>/proc/[a-z]*</i></dt> 
<dd></dd>
</dl>
<dl> 
 
<dd>Various other files and subdirectories under <i>/proc</i> expose system-wide information.</dd> 
 
<dd>See also:</dd>
</dl> <dl> 
<dt><b>proc_apm</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_buddyinfo</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_bus</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_cgroups</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_cmdline</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_config.gz</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_cpuinfo</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_crypto</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_devices</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_diskstats</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_dma</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_driver</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_execdomains</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_fb</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_filesystems</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_fs</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_ide</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_interrupts</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_iomem</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_ioports</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kallsyms</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kcore</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_key-users</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_keys</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kmsg</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kpagecgroup</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kpagecount</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_kpageflags</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_ksyms</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_loadavg</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_locks</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_malloc</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_meminfo</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_modules</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_mounts</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_mtrr</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_net</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_partitions</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_pci</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_profile</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_scsi</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_slabinfo</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_stat</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_swaps</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_sys</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_sysrq-trigger</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_sysvipc</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_timer_list</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_timer_stats</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_tty</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_uptime</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_version</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_vmstat</b>(5)</dt> 
<dd></dd> 
<dt><b>proc_zoneinfo</b>(5)</dt> 
<dd></dd>
</dl> <h2>NOTES</h2>
<p>Many files contain strings (e.g., the environment and command line) that are in the internal format, with subfields terminated by null bytes ('\0'). When inspecting such files, you may find that the results are more readable if you use a command of the following form to display them:</p>

<pre>$<b> cat <i>file</i> | tr '\000' '\n'</b>
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1), <b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-htop/">htop</a></b>(1), <b><a href="/docs/linux/man/1-init/">init</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-pstree/">pstree</a></b>(1), <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2), <b><a href="/docs/linux/man/5-slabinfo/">slabinfo</a></b>(5), <b><a href="/docs/linux/man/5-sysfs/">sysfs</a></b>(5), <b><a href="/docs/linux/man/7-hier/">hier</a></b>(7), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b>procinfo</b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8)</p>
<p>The Linux kernel source files: <i>Documentation/filesystems/proc.rst</i>, <i>Documentation/admin-guide/sysctl/fs.rst</i>, <i>Documentation/admin-guide/sysctl/kernel.rst</i>, <i>Documentation/admin-guide/sysctl/net.rst</i>, and <i>Documentation/admin-guide/sysctl/vm.rst</i>.</p>

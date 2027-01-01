---
title: "unhide-linux(8)"
name: "unhide-linux"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unhide-linux/"
description: "unhide – forensic tool to find hidden processes"
---

<p>unhide – forensic tool to find hidden processes</p> <h2>SYNOPSIS</h2>
<pre><code>unhide [OPTIONS] TEST_LIST
unhide-posix proc | sys</code></pre><h2>DESCRIPTION</h2>
<p><b>unhide</b> is a forensic tool to find processes hidden by rootkits, Linux kernel modules or by other techniques. It detects hidden processes using six techniques.</p> <h2>OPTIONS</h2>
<p>Options are only available for <b>unhide-linux</b> not for <b>unhide-posix</b>.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Do a double check in brute test to avoid false positive.</dd> 
<dt><b>-f</b></dt> 
<dd>Write a log file (unhide-linux.log) in the current directory.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help</dd> 
<dt><b>-m</b></dt> 
<dd>Do more checks. As of 2012-03-17 version, this option has only effect for the procfs, procall, checkopendir and checkchdir tests. <br/> Implies -v</dd> 
<dt><b>-r</b></dt> 
<dd>Use alternate version of sysinfo check in standard tests</dd> 
<dt><b>-V</b></dt> 
<dd>Show version and exit</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose, display warning message (default : don't display). This option may be repeated more than once.</dd> 
<dt><b>-u</b></dt> 
<dd>Do unbuffered write to stdout. This option could be useful when unhide is spawned by another process (e.g. it's used by unhideGui).</dd> 
<dt><b>-H</b></dt> 
<dd>Provide a slightly human frienlier output. This option adds ending messages to tests and indicates when no hidden process is found.</dd>
</dl> <h2>TEST_LIST</h2>
<p>The checks to do consist of one or more of the following tests. <br/> The standard tests are the aggregation of one or more elementary test(s).</p>
<p><b>Standard tests :</b></p>
<p>The <i>brute</i> technique consists of bruteforcing the all process IDs. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>proc</i> technique consists of comparing /proc with the output of /bin/ps.</p>
<p>The <i>procall</i> technique combinates proc and procfs tests. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>procfs</i> technique consists of comparing information gathered from /bin/ps with information gathered by walking in the procfs. <br/> With <b>-m</b> option, this test makes more checks, see <i>checkchdir</i> test. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>quick</i> technique combines the proc, procfs and sys techniques in a quick way. It's about 20 times faster but may give more false positives. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>reverse</i> technique consists of verifying that all threads seen by ps are also seen in procfs and by system calls. It is intended to verify that a rootkit has not killed a security tool (IDS or other) and make ps showing a fake process instead. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>sys</i> technique consists of comparing information gathered from /bin/ps with information gathered from system calls.</p>
<p><b>Elementary tests :</b></p>
<p>The <i>checkbrute</i> technique consists of bruteforcing the all process IDs. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkchdir</i> technique consists of comparing information gathered from /bin/ps with information gathered by making chdir() in the procfs. <br/> With the <b>-m</b> option, it also verify that the thread appears in its &quot;leader process&quot; threads list. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetaffinity</i> technique consists of comparing information gathered from /bin/ps with the result of call to the sched_getaffinity() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetparam</i> technique consists of comparing information gathered from /bin/ps with the result of call to the sched_getparam() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetpgid</i> technique consists of comparing information gathered from /bin/ps with the result of call to the getpgid() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetprio</i> technique consists of comparing information gathered from /bin/ps with the result of call to the getpriority() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkRRgetinterval</i> technique consists of comparing information gathered from /bin/ps with the result of call to the sched_rr_get_interval() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetsched</i> technique consists of comparing information gathered from /bin/ps with the result of call to the sched_getscheduler() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkgetsid</i> technique consists of comparing information gathered from /bin/ps with the result of call to the getsid() system function. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkkill</i> technique consists of comparing information gathered from /bin/ps with the result of call to the kill() system function. <br/> Note : no process is really killed by this test. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checknoprocps</i> technique consists of comparing the result of the call to each of the system functions. No comparison is done against /proc or the output of ps. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkopendir</i> technique consists of comparing information gathered from /bin/ps with information gathered by making opendir() in the procfs. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkproc</i> technique consists of comparing /proc with the output of /bin/ps. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkquick</i> technique combines the proc, procfs and sys techniques in a quick way. It's about 20 times faster but may give more false positives. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkreaddir</i> technique consists of comparing information gathered from /bin/ps with information gathered by making readdir() in /proc and /proc/pid/task. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checkreverse</i> technique consists of verifying that all threads seen by ps are also seen in procfs and by system calls. It is intended to verify that a rootkit has not killed a security tool (IDS or other) and make ps showing a fake process instead. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checksysinfo</i> technique consists of comparing the number of process seen by /bin/ps with information obtained from sysinfo() system call. <br/> This technique is only available with version unhide-linux.</p>
<p>The <i>checksysinfo2</i> technique is an alternate version of checksysinfo test. It might (or not) work better on kernel patched for RT, preempt or latency and with kernel that don't use the standard scheduler. <br/> It's also invoked by standard tests when using the <b>-r</b> option <br/> This technique is only available with version unhide-linux.</p> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if OK,</dd> 
<dt>1</dt> 
<dd>if a hidden or fake thread is found.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Quicker test:</dt> 
<dd>unhide quick</dd> 
<dt>Quick test:</dt> 
<dd>unhide quick reverse</dd> 
<dt>Standard test:</dt> 
<dd>unhide sys proc</dd> 
<dt>Deeper test:</dt> 
<dd>unhide -m -d sys procall brute reverse</dd>
</dl> <h2>BUGS</h2>
<p>Report <b>unhide</b> bugs on the bug tracker on GitHub (https://github.com/YJesus/Unhide/issues) <br/> With recent versions of Linux kernel (&gt; 2.6.33), the sysinfo test may report false positives. It may be due to optimization in the scheduler, the use of cgroup or even the use of systemd. The use of the PREEMPT-RT patch amplifies the occurrence of the problem. This is currently under investigation.</p> <h2>SEE ALSO</h2>
<p>unhide-tcp (8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Francois Marier (francois@debian.org) and Patrick Gouin (patrickg.github@free.fr). <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p> <h2>LICENSE</h2>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

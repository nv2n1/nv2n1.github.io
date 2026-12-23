---
title: "proc_pid_cmdline(5)"
name: "proc_pid_cmdline"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_cmdline/"
description: "/proc/pid/cmdline – command line"
---

<p>/proc/pid/cmdline – command line</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/cmdline</i></dt> 
<dd>This read-only file holds the complete command line for the process, unless the process is a zombie. In the latter case, there is nothing in this file: that is, a read on this file will return 0 characters.</dd>
<dd>For processes which are still running, the command-line arguments appear in this file in the same layout as they do in process memory: If the process is well-behaved, it is a set of strings separated by null bytes ('\0'), with a further null byte after the last string.</dd> 
 
<dd>This is the common case, but processes have the freedom to override the memory region and break assumptions about the contents or format of the <i>/proc/</i>pid<i>/cmdline</i> file.</dd> 
 
<dd>If, after an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), the process modifies its <i>argv</i> strings, those changes will show up here. This is not the same thing as modifying the <i>argv</i> array.</dd> 
 
<dd>Furthermore, a process may change the memory location that this file refers via <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) operations such as <b>PR_SET_MM_ARG_START</b>.</dd> 
 
<dd>Think of this file as the command line that the process wants you to see.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

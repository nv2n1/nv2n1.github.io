---
title: "proc_pid_map_files(5)"
name: "proc_pid_map_files"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_map_files/"
description: "/proc/pid/map_files/ – memory-mapped files"
---

<p>/proc/pid/map_files/ – memory-mapped files</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/map_files/</i> (since Linux 3.3)</dt> 
<dd>This subdirectory contains entries corresponding to memory-mapped files (see <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)). Entries are named by memory region start and end address pair (expressed as hexadecimal numbers), and are symbolic links to the mapped files themselves. Here is an example, with the output wrapped and reformatted to fit on an 80-column display:</dd>
<dd><pre>#<b> ls -l /proc/self/map_files/</b>
lr-------- 1 root root 64 Apr 16 21:31
            3252e00000-3252e20000 -&gt; /usr/lib64/ld-2.15.so
...
    </pre> </dd> 
 
<dd>Although these entries are present for memory regions that were mapped with the <b>MAP_FILE</b> flag, the way anonymous shared memory (regions created with the <b>MAP_ANON | MAP_SHARED</b> flags) is implemented in Linux means that such regions also appear on this directory. Here is an example where the target file is the deleted <i>/dev/zero</i> one:</dd> 
 
<dd><pre>lrw------- 1 root root 64 Apr 16 21:33
            7fc075d2f000-7fc075e6f000 -&gt; /dev/zero (deleted)
    </pre> </dd> 
 
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd> 
 
<dd>Until Linux 4.3, this directory appeared only if the <b>CONFIG_CHECKPOINT_RESTORE</b> kernel configuration option was enabled.</dd> 
 
<dd>Capabilities are required to read the contents of the symbolic links in this directory: before Linux 5.9, the reading process requires <b>CAP_SYS_ADMIN</b> in the initial user namespace; since Linux 5.9, the reading process must have either <b>CAP_SYS_ADMIN</b> or <b>CAP_CHECKPOINT_RESTORE</b> in the initial (i.e., root) user namespace.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

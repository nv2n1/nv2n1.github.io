---
title: "proc_pid_exe(5)"
name: "proc_pid_exe"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_exe/"
description: "/proc/pid/exe – symbolic link to program pathname"
---

<p>/proc/pid/exe – symbolic link to program pathname</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/exe</i></dt> 
<dd>Under Linux 2.2 and later, this file is a symbolic link containing the actual pathname of the executed command. This symbolic link can be dereferenced normally; attempting to open it will open the executable. You can even type <i>/proc/</i>pid<i>/exe</i> to run another copy of the same executable that is being run by process <i>pid</i>. If the pathname has been unlinked, the symbolic link will contain the string ' (deleted)' appended to the original pathname. In a multithreaded process, the contents of this symbolic link are not available if the main thread has already terminated (typically by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)).</dd>
<dd>Permission to dereference or read (<b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2)) this symbolic link is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd> 
 
<dd>Under Linux 2.0 and earlier, <i>/proc/</i>pid<i>/exe</i> is a pointer to the binary which was executed, and appears as a symbolic link. A <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) call on this file under Linux 2.0 returns a string in the format:</dd> 
 
<dd><pre>[device]:inode
    </pre> </dd> 
 
<dd>For example, [0301]:1502 would be inode 1502 on device major 03 (IDE, MFM, etc. drives) minor 01 (first partition on the first drive).</dd> 
 
<dd><b><a href="/docs/linux/man/1-find/">find</a></b>(1) with the <i>-inum</i> option can be used to locate the file.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

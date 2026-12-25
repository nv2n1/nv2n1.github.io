---
title: "PR_SET_MM_EXE_FILE(2)"
name: "pr_set_mm_exe_file"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_exe_file/"
description: "pr_set_mm_exe_file – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_EXE_FILE – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_EXE_FILE, long fd, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Supersede the <i>/proc/</i>pid<i>/exe</i> symbolic link with a new one pointing to a new executable file identified by the file descriptor provided in the <i>fd</i> argument. The file descriptor should be obtained with a regular <b><a href="/docs/linux/man/2-open/">open</a></b>(2) call.</p>
<p>To change the symbolic link, one needs to unmap all existing executable memory areas, including those created by the kernel itself (for example the kernel usually creates at least one executable memory area for the ELF <i>.text</i> section).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The file is not executable.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The file descriptor passed in <i>fd</i> is not valid.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>This is the second attempt to change the <i>/proc/</i>pid<i>/exe</i> symbolic link.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/exe</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p>
<p>In Linux 4.9 and earlier, the <b>PR_SET_MM_EXE_FILE</b> operation can be performed only once in a process's lifetime; attempting to perform the operation a second time results in the error <b>EPERM</b>. This restriction was enforced for security reasons that were subsequently deemed specious, and the restriction was removed in Linux 4.10 because some user-space applications needed to perform this operation more than once.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const), <b><a href="/docs/linux/man/5-proc_pid_exe/">proc_pid_exe</a></b>(5)</p>

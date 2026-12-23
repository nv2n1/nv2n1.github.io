---
title: "proc_thread-self(5)"
name: "proc_thread-self"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_thread-self/"
description: "/proc/pid/task/, /proc/tid/, /proc/thread-self/ – thread information"
---

<p>/proc/pid/task/, /proc/tid/, /proc/thread-self/ – thread information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/task/</i> (since Linux 2.6.0)</dt> 
<dd>This is a directory that contains one subdirectory for each thread in the process. The name of each subdirectory is the numerical thread ID (<i>tid</i>) of the thread (see <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2)).</dd>
<dd>Within each of these subdirectories, there is a set of files with the same names and contents as under the <i>/proc/</i>pid directories. For attributes that are shared by all threads, the contents for each of the files under the <i>task/</i>tid subdirectories will be the same as in the corresponding file in the parent <i>/proc/</i>pid directory (e.g., in a multithreaded process, all of the <i>task/</i>tid<i>/cwd</i> files will have the same value as the <i>/proc/</i>pid<i>/cwd</i> file in the parent directory, since all of the threads in a process share a working directory). For attributes that are distinct for each thread, the corresponding files under <i>task/</i>tid may have different values (e.g., various fields in each of the <i>task/</i>tid<i>/status</i> files may be different for each thread), or they might not exist in <i>/proc/</i>pid at all.</dd> 
 
<dd>In a multithreaded process, the contents of the <i>/proc/</i>pid<i>/task</i> directory are not available if the main thread has already terminated (typically by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)).</dd> 
 
<dd>See also:</dd></dl> <dl> 
<dt><b>proc_tid_children</b>(5).</dt> 

</dl> <dl> 
<dt><i>/proc/</i>tid<i>/</i></dt> 
<dd>There is a numerical subdirectory for each running thread that is not a thread group leader (i.e., a thread whose thread ID is not the same as its process ID); the subdirectory is named by the thread ID. Each one of these subdirectories contains files and subdirectories exposing information about the thread with the thread ID <i>tid</i>. The contents of these directories are the same as the corresponding <i>/proc/</i>pid<i>/task/</i>tid directories.</dd>
<dd>The <i>/proc/</i>tid subdirectories are <i>not</i> visible when iterating through <i>/proc</i> with <b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2) (and thus are <i>not</i> visible when one uses <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) to view the contents of <i>/proc</i>). However, the pathnames of these directories are visible to (i.e., usable as arguments in) system calls that operate on pathnames.</dd></dl>
<dl> 
<dt><i>/proc/thread-self/</i> (since Linux 3.17)</dt> 
<dd>This directory refers to the thread accessing the <i>/proc</i> filesystem, and is identical to the <i>/proc/self/task/</i>tid directory named by the process thread ID (<i>tid</i>) of the same thread.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>

---
title: "sem_open(3)"
name: "sem_open"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_open/"
description: "sem_open – initialize and open a named semaphore"
---

<p>sem_open – initialize and open a named semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;           /* For O_* constants */
#include &lt;sys/stat.h&gt;        /* For mode constants */
#include &lt;semaphore.h&gt;
sem_t *sem_open(const char *name, int oflag, ...
                /* mode_t mode, unsigned int value */ );</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_open</b>() creates a new POSIX semaphore or opens an existing semaphore. The semaphore is identified by <i>name</i>. For details of the construction of <i>name</i>, see <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7).</p>
<p>The <i>oflag</i> argument specifies flags that control the operation of the call. (Definitions of the flags values can be obtained by including <i>&lt;fcntl.h&gt;</i>.) If <b>O_CREAT</b> is specified in <i>oflag</i>, then the semaphore is created if it does not already exist. The owner (user ID) of the semaphore is set to the effective user ID of the calling process. The group ownership (group ID) is set to the effective group ID of the calling process. If both <b>O_CREAT</b> and <b>O_EXCL</b> are specified in <i>oflag</i>, then an error is returned if a semaphore with the given <i>name</i> already exists.</p>
<p>If <b>O_CREAT</b> is specified in <i>oflag</i>, then two additional arguments must be supplied. The <i>mode</i> argument specifies the permissions to be placed on the new semaphore, as for <b><a href="/docs/linux/man/2-open/">open</a></b>(2). (Symbolic definitions for the permissions bits can be obtained by including <i>&lt;sys/stat.h&gt;</i>.) The permissions settings are masked against the process umask. Both read and write permission should be granted to each class of user that will access the semaphore. The <i>value</i> argument specifies the initial value for the new semaphore. If <b>O_CREAT</b> is specified, and a semaphore with the given <i>name</i> already exists, then <i>mode</i> and <i>value</i> are ignored.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sem_open</b>() returns the address of the new semaphore; this address is used when calling other semaphore-related functions. On error, <b>sem_open</b>() returns <b>SEM_FAILED</b>, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The semaphore exists, but the caller does not have permission to open it.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>Both <b>O_CREAT</b> and <b>O_EXCL</b> were specified in <i>oflag</i>, but a semaphore with this <i>name</i> already exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>value</i> was greater than <b>SEM_VALUE_MAX</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>name</i> consists of just &quot;/&quot;, followed by no other characters.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>name</i> was too long.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The <b>O_CREAT</b> flag was not specified in <i>oflag</i> and no semaphore with this <i>name</i> exists; or, <b>O_CREAT</b> was specified, but <i>name</i> wasn't well formed.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_open ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_close/">sem_close</a></b>(3), <b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>

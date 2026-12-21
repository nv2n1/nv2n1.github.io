---

title: "semtimedop(2)"
name: "semtimedop"
section: "2"
letter: "s"
url: "/docs/linux/man/2-semtimedop/"
description: "semop, semtimedop – System V semaphore operations"
---

<p>semop, semtimedop – System V semaphore operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semop(int semid, struct sembuf *sops, size_t nsops);
int semtimedop(int semid, struct sembuf *sops, size_t nsops,
               const struct timespec *_Nullable timeout);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>semtimedop():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Each semaphore in a System V semaphore set has the following associated values:</p>

<pre>unsigned short  semval;   /* semaphore value */
unsigned short  semzcnt;  /* # waiting for zero */
unsigned short  semncnt;  /* # waiting for increase */
pid_t           sempid;   /* PID of process that last
                             modified the semaphore value */
</pre><p><b>semop</b>() performs operations on selected semaphores in the set indicated by <i>semid</i>. Each of the <i>nsops</i> elements in the array pointed to by <i>sops</i> is a structure that specifies an operation to be performed on a single semaphore. The elements of this structure are of type <i>struct sembuf</i>, containing the following members:</p>

<pre>unsigned short sem_num;  /* semaphore number */
short          sem_op;   /* semaphore operation */
short          sem_flg;  /* operation flags */
</pre><p>Flags recognized in <i>sem_flg</i> are <b>IPC_NOWAIT</b> and <b>SEM_UNDO</b>. If an operation specifies <b>SEM_UNDO</b>, it will be automatically undone when the process terminates.</p>
<p>The set of operations contained in <i>sops</i> is performed in <i>array order</i>, and <i>atomically</i>, that is, the operations are performed either as a complete unit, or not at all. The behavior of the system call if not all operations can be performed immediately depends on the presence of the <b>IPC_NOWAIT</b> flag in the individual <i>sem_flg</i> fields, as noted below.</p>
<p>Each operation is performed on the <i>sem_num</i>-th semaphore of the semaphore set, where the first semaphore of the set is numbered 0. There are three types of operation, distinguished by the value of <i>sem_op</i>.</p>
<p>If <i>sem_op</i> is a positive integer, the operation adds this value to the semaphore value (<i>semval</i>). Furthermore, if <b>SEM_UNDO</b> is specified for this operation, the system subtracts the value <i>sem_op</i> from the semaphore adjustment (<i>semadj</i>) value for this semaphore. This operation can always proceed—it never forces a thread to wait. The calling process must have alter permission on the semaphore set.</p>
<p>If <i>sem_op</i> is zero, the process must have read permission on the semaphore set. This is a &quot;wait-for-zero&quot; operation: if <i>semval</i> is zero, the operation can immediately proceed. Otherwise, if <b>IPC_NOWAIT</b> is specified in <i>sem_flg</i>, <b>semop</b>() fails with <i>errno</i> set to <b>EAGAIN</b> (and none of the operations in <i>sops</i> is performed). Otherwise, <i>semzcnt</i> (the count of threads waiting until this semaphore's value becomes zero) is incremented by one and the thread sleeps until one of the following occurs:</p>
<dl> 
<dt>•</dt> 
<dd><i>semval</i> becomes 0, at which time the value of <i>semzcnt</i> is decremented.</dd> 
<dt>•</dt> 
<dd>The semaphore set is removed: <b>semop</b>() fails, with <i>errno</i> set to <b>EIDRM</b>.</dd> 
<dt>•</dt> 
<dd>The calling thread catches a signal: the value of <i>semzcnt</i> is decremented and <b>semop</b>() fails, with <i>errno</i> set to <b>EINTR</b>.</dd>
</dl>
<p>If <i>sem_op</i> is less than zero, the process must have alter permission on the semaphore set. If <i>semval</i> is greater than or equal to the absolute value of <i>sem_op</i>, the operation can proceed immediately: the absolute value of <i>sem_op</i> is subtracted from <i>semval</i>, and, if <b>SEM_UNDO</b> is specified for this operation, the system adds the absolute value of <i>sem_op</i> to the semaphore adjustment (<i>semadj</i>) value for this semaphore. If the absolute value of <i>sem_op</i> is greater than <i>semval</i>, and <b>IPC_NOWAIT</b> is specified in <i>sem_flg</i>, <b>semop</b>() fails, with <i>errno</i> set to <b>EAGAIN</b> (and none of the operations in <i>sops</i> is performed). Otherwise, <i>semncnt</i> (the counter of threads waiting for this semaphore's value to increase) is incremented by one and the thread sleeps until one of the following occurs:</p>
<dl> 
<dt>•</dt> 
<dd><i>semval</i> becomes greater than or equal to the absolute value of <i>sem_op</i>: the operation now proceeds, as described above.</dd> 
<dt>•</dt> 
<dd>The semaphore set is removed from the system: <b>semop</b>() fails, with <i>errno</i> set to <b>EIDRM</b>.</dd> 
<dt>•</dt> 
<dd>The calling thread catches a signal: the value of <i>semncnt</i> is decremented and <b>semop</b>() fails, with <i>errno</i> set to <b>EINTR</b>.</dd>
</dl>
<p>On successful completion, the <i>sempid</i> value for each semaphore specified in the array pointed to by <i>sops</i> is set to the caller's process ID. In addition, the <i>sem_otime</i> is set to the current time.</p> <h3>semtimedop()</h3>
<p><b>semtimedop</b>() behaves identically to <b>semop</b>() except that in those cases where the calling thread would sleep, the duration of that sleep is limited by the amount of elapsed time specified by the <i>timespec</i> structure whose address is passed in the <i>timeout</i> argument. (This sleep interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the interval may overrun by a small amount.) If the specified time limit has been reached, <b>semtimedop</b>() fails with <i>errno</i> set to <b>EAGAIN</b> (and none of the operations in <i>sops</i> is performed). If the <i>timeout</i> argument is NULL, then <b>semtimedop</b>() behaves exactly like <b>semop</b>().</p>
<p>Note that if <b>semtimedop</b>() is interrupted by a signal, causing the call to fail with the error <b>EINTR</b>, the contents of <i>timeout</i> are left unchanged.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>semop</b>() and <b>semtimedop</b>() return 0. On failure, they return -1, and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The argument <i>nsops</i> is greater than <b>SEMOPM</b>, the maximum number of operations allowed per system call.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have the permissions required to perform the specified semaphore operations, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>An operation could not proceed immediately and either <b>IPC_NOWAIT</b> was specified in <i>sem_flg</i> or the time limit specified in <i>timeout</i> expired.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An address specified in either the <i>sops</i> or the <i>timeout</i> argument isn't accessible.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>For some operation the value of <i>sem_num</i> is less than 0 or greater than or equal to the number of semaphores in the set.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The semaphore set was removed.</dd> 
<dt><b>EINTR</b></dt> 
<dd>While blocked in this system call, the thread caught a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The semaphore set doesn't exist, or <i>semid</i> is less than zero, or <i>nsops</i> has a nonpositive value.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The <i>sem_flg</i> of some operation specified <b>SEM_UNDO</b> and the system does not have enough memory to allocate the undo structure.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>For some operation <i>sem_op+semval</i> is greater than <b>SEMVMX</b>, the implementation dependent maximum value for <i>semval</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>semop</b>()</dt> 
<dd>SVr4, POSIX.1-2001.</dd> 
<dt><b>semtimedop</b>()</dt> 
<dd>SVr4, Linux 2.5.52 (backported into Linux 2.4.22), glibc 2.3.3.</dd>
</dl> <h2>NOTES</h2>
<p>The <i>sem_undo</i> structures of a process aren't inherited by the child produced by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), but they are inherited across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) system call.</p>
<p><b>semop</b>() is never automatically restarted after being interrupted by a signal handler, regardless of the setting of the <b>SA_RESTART</b> flag when establishing a signal handler.</p>
<p>A semaphore adjustment (<i>semadj</i>) value is a per-process, per-semaphore integer that is the negated sum of all operations performed on a semaphore specifying the <b>SEM_UNDO</b> flag. Each process has a list of <i>semadj</i> values—one value for each semaphore on which it has operated using <b>SEM_UNDO</b>. When a process terminates, each of its per-semaphore <i>semadj</i> values is added to the corresponding semaphore, thus undoing the effect of that process's operations on the semaphore (but see BUGS below). When a semaphore's value is directly set using the <b>SETVAL</b> or <b>SETALL</b> request to <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), the corresponding <i>semadj</i> values in all processes are cleared. The <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_SYSVSEM</b> flag allows more than one process to share a <i>semadj</i> list; see <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) for details.</p>
<p>The <i>semval</i>, <i>sempid</i>, <i>semzcnt</i>, and <i>semnct</i> values for a semaphore can all be retrieved using appropriate <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2) calls.</p> <h3>Semaphore limits</h3>
<p>The following limits on semaphore set resources affect the <b>semop</b>() call:</p>
<dl> 
<dt><b>SEMOPM</b></dt> 
<dd>Maximum number of operations allowed for one <b>semop</b>() call. Before Linux 3.19, the default value for this limit was 32. Since Linux 3.19, the default value is 500. On Linux, this limit can be read and modified via the third field of <i>/proc/sys/kernel/sem</i>. <i>Note</i>: this limit should not be raised above 1000, because of the risk of that <b>semop</b>() fails due to kernel memory fragmentation when allocating memory to copy the <i>sops</i> array.</dd> 
<dt><b>SEMVMX</b></dt> 
<dd>Maximum allowable value for <i>semval</i>: implementation dependent (32767).</dd>
</dl>
<p>The implementation has no intrinsic limits for the adjust on exit maximum value (<b>SEMAEM</b>), the system wide maximum number of undo structures (<b>SEMMNU</b>) and the per-process maximum number of undo entries system parameters.</p> <h2>BUGS</h2>
<p>When a process terminates, its set of associated <i>semadj</i> structures is used to undo the effect of all of the semaphore operations it performed with the <b>SEM_UNDO</b> flag. This raises a difficulty: if one (or more) of these semaphore adjustments would result in an attempt to decrease a semaphore's value below zero, what should an implementation do? One possible approach would be to block until all the semaphore adjustments could be performed. This is however undesirable since it could force process termination to block for arbitrarily long periods. Another possibility is that such semaphore adjustments could be ignored altogether (somewhat analogously to failing when <b>IPC_NOWAIT</b> is specified for a semaphore operation). Linux adopts a third approach: decreasing the semaphore value as far as possible (i.e., to zero) and allowing process termination to proceed immediately.</p>
<p>In Linux 2.6.x, x &lt;= 10, there is a bug that in some circumstances prevents a thread that is waiting for a semaphore value to become zero from being woken up when the value does actually become zero. This bug is fixed in Linux 2.6.11.</p> <h2>EXAMPLES</h2>
<p>The following code segment uses <b>semop</b>() to atomically wait for the value of semaphore 0 to become zero, and then increment the semaphore value by one.</p>

<pre>struct sembuf sops[2];
int semid;
/* Code to set <i>semid</i> omitted */
sops[0].sem_num = 0;        /* Operate on semaphore 0 */
sops[0].sem_op = 0;         /* Wait for value to equal 0 */
sops[0].sem_flg = 0;
sops[1].sem_num = 0;        /* Operate on semaphore 0 */
sops[1].sem_op = 1;         /* Increment value by one */
sops[1].sem_flg = 0;
if (semop(semid, sops, 2) == -1) {
    perror(&quot;semop&quot;);
    exit(EXIT_FAILURE);
}
</pre><p>A further example of the use of <b>semop</b>() can be found in <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>

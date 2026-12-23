---
title: "semop(3)"
name: "semop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semop/"
description: "semop – XSI semaphore operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>semop – XSI semaphore operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semop(int semid, struct sembuf *sops, size_t nsops);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>semop</i>() function operates on XSI semaphores (see the Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>semop</i>() function shall perform atomically a user-defined array of semaphore operations in array order on the set of semaphores associated with the semaphore identifier specified by the argument <i>semid</i>.</p>
<p>The argument <i>sops</i> is a pointer to a user-defined array of semaphore operation structures. The implementation shall not modify elements of this array unless the application uses implementation-defined extensions.</p>
<p>The argument <i>nsops</i> is the number of such structures in the array.</p>
<p>Each structure, <b>sembuf</b>, includes the following members:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Member Type</b></td> <td style="text-align: center; border-right-style: solid;"><b>Member Name</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>unsigned short</b></td> <td style="border-right-style: solid;"><i>sem_num</i></td> <td>Semaphore number.</td> </tr> <tr> <td style="border-right-style: solid;"><b>short</b></td> <td style="border-right-style: solid;"><i>sem_op</i></td> <td>Semaphore operation.</td> </tr> <tr> <td style="border-right-style: solid;"><b>short</b></td> <td style="border-right-style: solid;"><i>sem_flg</i></td> <td>Operation flags.</td> </tr>
</table>
<p>Each semaphore operation specified by <i>sem_op</i> is performed on the corresponding semaphore specified by <i>semid</i> and <i>sem_num</i>.</p>
<p>The variable <i>sem_op</i> specifies one of three semaphore operations:</p>
<dl> 
<dt> 1.</dt> 
<dd>If <i>sem_op</i> is a negative integer and the calling process has alter permission, one of the following shall occur:</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>If <i>semval</i>(see <i>&lt;sys/sem.h&gt;</i>) is greater than or equal to the absolute value of <i>sem_op</i>, the absolute value of <i>sem_op</i> is subtracted from <i>semval</i>. Also, if (<i>sem_flg</i> &amp;SEM_UNDO) is non-zero, the absolute value of <i>sem_op</i> shall be added to the <i>semadj</i> value of the calling process for the specified semaphore.</dd> 
<dt> *</dt> 
<dd>If <i>semval</i> is less than the absolute value of <i>sem_op</i> and (<i>sem_flg</i> &amp;IPC_NOWAIT) is non-zero, <i>semop</i>() shall return immediately.</dd> 
<dt> *</dt> 
<dd>If <i>semval</i> is less than the absolute value of <i>sem_op</i> and (<i>sem_flg</i> &amp;IPC_NOWAIT) is 0, <i>semop</i>() shall increment the <i>semncnt</i> associated with the specified semaphore and suspend execution of the calling thread until one of the following conditions occurs:</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>The value of <i>semval</i> becomes greater than or equal to the absolute value of <i>sem_op</i>. When this occurs, the value of <i>semncnt</i> associated with the specified semaphore shall be decremented, the absolute value of <i>sem_op</i> shall be subtracted from <i>semval</i> and, if (<i>sem_flg</i> &amp;SEM_UNDO) is non-zero, the absolute value of <i>sem_op</i> shall be added to the <i>semadj</i> value of the calling process for the specified semaphore.</dd> 
<dt>--</dt> 
<dd>The <i>semid</i> for which the calling thread is awaiting action is removed from the system. When this occurs, <i>errno</i> shall be set to <b>[EIDRM]</b> and -1 shall be returned.</dd> 
<dt>--</dt> 
<dd>The calling thread receives a signal that is to be caught. When this occurs, the value of <i>semncnt</i> associated with the specified semaphore shall be decremented, and the calling thread shall resume execution in the manner prescribed in <i><i>sigaction</i>()</i>.</dd>
</dl> <dl> 
<dt> 2.</dt> 
<dd>If <i>sem_op</i> is a positive integer and the calling process has alter permission, the value of <i>sem_op</i> shall be added to <i>semval</i> and, if (<i>sem_flg</i> &amp;SEM_UNDO) is non-zero, the value of <i>sem_op</i> shall be subtracted from the <i>semadj</i> value of the calling process for the specified semaphore.</dd> 
<dt> 3.</dt> 
<dd>If <i>sem_op</i> is 0 and the calling process has read permission, one of the following shall occur:</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>If <i>semval</i> is 0, <i>semop</i>() shall return immediately.</dd> 
<dt> *</dt> 
<dd>If <i>semval</i> is non-zero and (<i>sem_flg</i> &amp;IPC_NOWAIT) is non-zero, <i>semop</i>() shall return immediately.</dd> 
<dt> *</dt> 
<dd>If <i>semval</i> is non-zero and (<i>sem_flg</i> &amp;IPC_NOWAIT) is 0, <i>semop</i>() shall increment the <i>semzcnt</i> associated with the specified semaphore and suspend execution of the calling thread until one of the following occurs:</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>The value of <i>semval</i> becomes 0, at which time the value of <i>semzcnt</i> associated with the specified semaphore shall be decremented.</dd> 
<dt>--</dt> 
<dd>The <i>semid</i> for which the calling thread is awaiting action is removed from the system. When this occurs, <i>errno</i> shall be set to <b>[EIDRM]</b> and -1 shall be returned.</dd> 
<dt>--</dt> 
<dd>The calling thread receives a signal that is to be caught. When this occurs, the value of <i>semzcnt</i> associated with the specified semaphore shall be decremented, and the calling thread shall resume execution in the manner prescribed in <i><i>sigaction</i>()</i>.</dd>
</dl> <p>Upon successful completion, the value of <i>sempid</i> for each semaphore specified in the array pointed to by <i>sops</i> shall be set to the process ID of the calling process. Also, the <i>sem_otime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>semop</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>semop</i>() function shall fail if:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The value of <i>nsops</i> is greater than the system-imposed maximum.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Operation permission is denied to the calling process; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The operation would result in suspension of the calling process but (<i>sem_flg</i> &amp;IPC_NOWAIT) is non-zero.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The value of <i>sem_num</i> is greater than or equal to the number of semaphores in the set associated with <i>semid</i>.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The semaphore identifier <i>semid</i> is removed from the system.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>semop</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>semid</i> is not a valid semaphore identifier, or the number of individual semaphores for which the calling process requests a SEM_UNDO would exceed the system-imposed limit.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The limit on the number of individual processes requesting a SEM_UNDO would be exceeded.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>An operation would cause a <i>semval</i> to overflow the system-imposed limit, or an operation would cause a <i>semadj</i> value to overflow the system-imposed limit.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Setting Values in Semaphores</h3>
<p>The following example sets the values of the two semaphores associated with the <i>semid</i> identifier to the values contained in the <i>sb</i> array.</p>
 <pre>#include &lt;sys/sem.h&gt;
...
int semid;
struct sembuf sb[2];
int nsops = 2;
int result;</pre>
<pre>/* Code to initialize semid. */
...</pre>
<pre>/* Adjust value of semaphore in the semaphore array semid. */
sb[0].sem_num = 0;
sb[0].sem_op = -1;
sb[0].sem_flg = SEM_UNDO | IPC_NOWAIT;
sb[1].sem_num = 1;
sb[1].sem_op = 1;
sb[1].sem_flg = 0;</pre>
<pre>result = semop(semid, sb, nsops);</pre> <h3>Creating a Semaphore Identifier</h3>
<p>The following example gets a unique semaphore key using the <i>ftok</i>() function, then gets a semaphore ID associated with that key using the <i>semget</i>() function (the first call also tests to make sure the semaphore exists). If the semaphore does not exist, the program creates it, as shown by the second call to <i>semget</i>(). In creating the semaphore for the queuing process, the program attempts to create one semaphore with read/write permission for all. It also uses the IPC_EXCL flag, which forces <i>semget</i>() to fail if the semaphore already exists.</p>
<p>After creating the semaphore, the program uses calls to <i>semctl</i>() and <i>semop</i>() to initialize it to the values in the <i>sbuf</i> array. The number of processes that can execute concurrently without queuing is initially set to 2. The final call to <i>semget</i>() creates a semaphore identifier that can be used later in the program.</p>
<p>Processes that obtain <i>semid</i> without creating it check that <i>sem_otime</i> is non-zero, to ensure that the creating process has completed the <i>semop</i>() initialization.</p>
<p>The final call to <i>semop</i>() acquires the semaphore and waits until it is free; the SEM_UNDO option releases the semaphore when the process exits, waiting until there are less than two processes running concurrently.</p>
 <pre>#include &lt;stdio.h&gt;
#include &lt;sys/sem.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdlib.h&gt;
...
key_t semkey;
int semid;
struct sembuf sbuf;
union semun {
    int val;
    struct semid_ds *buf;
    unsigned short *array;
} arg;
struct semid_ds ds;
...
/* Get unique key for semaphore. */
if ((semkey = ftok(&quot;/tmp&quot;, 'a')) == (key_t) -1) {
    perror(&quot;IPC error: ftok&quot;); exit(1);
}</pre>
<pre>/* Get semaphore ID associated with this key. */
if ((semid = semget(semkey, 0, 0)) == -1) {</pre>
<pre>    /* Semaphore does not exist - Create. */
    if ((semid = semget(semkey, 1, IPC_CREAT | IPC_EXCL | S_IRUSR |
        S_IWUSR | S_IRGRP | S_IWGRP | S_IROTH | S_IWOTH)) != -1)
    {
        /* Initialize the semaphore. */
        arg.val = 0;
        sbuf.sem_num = 0;
        sbuf.sem_op = 2;  /* This is the number of runs without queuing. */
        sbuf.sem_flg = 0;
        if (semctl(semid, 0, SETVAL, arg) == -1
            || semop(semid, &amp;sbuf, 1) == -1) {
            perror(&quot;IPC error: semop&quot;); exit(1);
        }
    }
    else if (errno == EEXIST) {
        if ((semid = semget(semkey, 0, 0)) == -1) {
            perror(&quot;IPC error 1: semget&quot;); exit(1);
        }
        goto check_init;
    }
    else {
        perror(&quot;IPC error 2: semget&quot;); exit(1);
    }
}
else
{
    /* Check that semid has completed initialization. */
    /* An application can use a retry loop at this point rather than
       exiting. */
    check_init:
    arg.buf = &amp;ds;
    if (semctl(semid, 0, IPC_STAT, arg) &lt; 0) {
        perror(&quot;IPC error 3: semctl&quot;); exit(1);
    }
    if (ds.sem_otime == 0) {
        perror(&quot;IPC error 4: semctl&quot;); exit(1);
    }
}
...
sbuf.sem_num = 0;
sbuf.sem_op = -1;
sbuf.sem_flg = SEM_UNDO;
if (semop(semid, &amp;sbuf, 1) == -1) {
    perror(&quot;IPC Error: semop&quot;); exit(1);
}</pre> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>exec</i></i>, <i><i>exit</i>()</i>, <i><i>fork</i>()</i>, <i><i>semctl</i>()</i>, <i><i>semget</i>()</i>, <i><i>sem_close</i>()</i>, <i><i>sem_destroy</i>()</i>, <i><i>sem_getvalue</i>()</i>, <i><i>sem_init</i>()</i>, <i><i>sem_open</i>()</i>, <i><i>sem_post</i>()</i>, <i><i>sem_trywait</i>()</i>, <i><i>sem_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>, <i><b>&lt;sys_ipc.h&gt;</b></i>, <i><b>&lt;sys_sem.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

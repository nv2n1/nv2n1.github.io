---

title: "semctl(2)"
name: "semctl"
section: "2"
letter: "s"
url: "/docs/linux/man/2-semctl/"
description: "semctl – System V semaphore control operations"
---

<p>semctl – System V semaphore control operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semctl(int semid, int semnum, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>semctl</b>() performs the control operation specified by <i>op</i> on the System V semaphore set identified by <i>semid</i>, or on the <i>semnum</i>-th semaphore of that set. (The semaphores in a set are numbered starting at 0.)</p>
<p>This function has three or four arguments, depending on <i>op</i>. When there are four, the fourth has the type <i>union semun</i>. The <i>calling program</i> must define this union as follows:</p>

<pre>union semun {
    int              val;    /* Value for SETVAL */
    struct semid_ds *buf;    /* Buffer for IPC_STAT, IPC_SET */
    unsigned short  *array;  /* Array for GETALL, SETALL */
    struct seminfo  *__buf;  /* Buffer for IPC_INFO
                                (Linux-specific) */
};
</pre><p>The <i>semid_ds</i> data structure is defined in <i>&lt;sys/sem.h&gt;</i> as follows:</p>

<pre>struct semid_ds {
    struct ipc_perm sem_perm;  /* Ownership and permissions */
    time_t          sem_otime; /* Last semop time */
    time_t          sem_ctime; /* Creation time/time of last
                                  modification via semctl() */
    unsigned long   sem_nsems; /* # of semaphores in set */
};
</pre><p>The fields of the <i>semid_ds</i> structure are as follows:</p>
<dl> 
<dt><i>sem_perm</i></dt> 
<dd>This is an <i>ipc_perm</i> structure (see below) that specifies the access permissions on the semaphore set.</dd> 
<dt><i>sem_otime</i></dt> 
<dd>Time of last <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) system call.</dd> 
<dt><i>sem_ctime</i></dt> 
<dd>Time of creation of semaphore set or time of last <b>semctl</b>() <b>IPCSET</b>, <b>SETVAL</b>, or <b>SETALL</b> operation.</dd> 
<dt><i>sem_nsems</i></dt> 
<dd>Number of semaphores in the set. Each semaphore of the set is referenced by a nonnegative integer ranging from <b>0</b> to <i>sem_nsems-1</i>.</dd>
</dl>
<p>The <i>ipc_perm</i> structure is defined as follows (the highlighted fields are settable using <b>IPC_SET</b>):</p>

<pre>struct ipc_perm {
    key_t          __key; /* Key supplied to semget(2) */
    uid_t          <b>uid</b>;   /* Effective UID of owner */
    gid_t          <b>gid</b>;   /* Effective GID of owner */
    uid_t          cuid;  /* Effective UID of creator */
    gid_t          cgid;  /* Effective GID of creator */
    unsigned short <b>mode</b>;  /* Permissions */
    unsigned short __seq; /* Sequence number */
};
</pre><p>The least significant 9 bits of the <i>mode</i> field of the <i>ipc_perm</i> structure define the access permissions for the shared memory segment. The permission bits are as follows:</p>
<table> <tr> <td>0400</td> <td>Read by user</td> </tr> <tr> <td>0200</td> <td>Write by user</td> </tr> <tr> <td>0040</td> <td>Read by group</td> </tr> <tr> <td>0020</td> <td>Write by group</td> </tr> <tr> <td>0004</td> <td>Read by others</td> </tr> <tr> <td>0002</td> <td>Write by others</td> </tr>
</table>
<p>In effect, &quot;write&quot; means &quot;alter&quot; for a semaphore set. Bits 0100, 0010, and 0001 (the execute bits) are unused by the system.</p>
<p>Valid values for <i>op</i> are:</p>
<dl> 
<dt><b>IPC_STAT</b></dt> 
<dd>Copy information from the kernel data structure associated with <i>semid</i> into the <i>semid_ds</i> structure pointed to by <i>arg.buf</i>. The argument <i>semnum</i> is ignored. The calling process must have read permission on the semaphore set.</dd> 
<dt><b>IPC_SET</b></dt> 
<dd>Write the values of some members of the <i>semid_ds</i> structure pointed to by <i>arg.buf</i> to the kernel data structure associated with this semaphore set, updating also its <i>sem_ctime</i> member.</dd>
<dd>The following members of the structure are updated: <i>sem_perm.uid</i>, <i>sem_perm.gid</i>, and (the least significant 9 bits of) <i>sem_perm.mode</i>.</dd> 
 
<dd>The effective UID of the calling process must match the owner (<i>sem_perm.uid</i>) or creator (<i>sem_perm.cuid</i>) of the semaphore set, or the caller must be privileged. The argument <i>semnum</i> is ignored.</dd></dl>
<dl> 
<dt><b>IPC_RMID</b></dt> 
<dd>Immediately remove the semaphore set, awakening all processes blocked in <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) calls on the set (with an error return and <i>errno</i> set to <b>EIDRM</b>). The effective user ID of the calling process must match the creator or owner of the semaphore set, or the caller must be privileged. The argument <i>semnum</i> is ignored.</dd> 
<dt><b>IPC_INFO</b> (Linux-specific)</dt> 
<dd>Return information about system-wide semaphore limits and parameters in the structure pointed to by <i>arg.__buf</i>. This structure is of type <i>seminfo</i>, defined in <i>&lt;sys/sem.h&gt;</i> if the <b>_GNU_SOURCE</b> feature test macro is defined:</dd>
<dd><pre>struct seminfo {
    int semmap;  /* Number of entries in semaphore
                    map; unused within kernel */
    int semmni;  /* Maximum number of semaphore sets */
    int semmns;  /* Maximum number of semaphores in all
                    semaphore sets */
    int semmnu;  /* System-wide maximum number of undo
                    structures; unused within kernel */
    int semmsl;  /* Maximum number of semaphores in a
                    set */
    int semopm;  /* Maximum number of operations for
                    semop(2) */
    int semume;  /* Maximum number of undo entries per
                    process; unused within kernel */
    int semusz;  /* Size of struct sem_undo */
    int semvmx;  /* Maximum semaphore value */
    int semaem;  /* Max. value that can be recorded for
                    semaphore adjustment (SEM_UNDO) */
};
    </pre> </dd> 
 
<dd>The <i>semmsl</i>, <i>semmns</i>, <i>semopm</i>, and <i>semmni</i> settings can be changed via <i>/proc/sys/kernel/sem</i>; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for details.</dd></dl>
<dl> 
<dt><b>SEM_INFO</b> (Linux-specific)</dt> 
<dd>Return a <i>seminfo</i> structure containing the same information as for <b>IPC_INFO</b>, except that the following fields are returned with information about system resources consumed by semaphores: the <i>semusz</i> field returns the number of semaphore sets that currently exist on the system; and the <i>semaem</i> field returns the total number of semaphores in all semaphore sets on the system.</dd> 
<dt><b>SEM_STAT</b> (Linux-specific)</dt> 
<dd>Return a <i>semid_ds</i> structure as for <b>IPC_STAT</b>. However, the <i>semid</i> argument is not a semaphore identifier, but instead an index into the kernel's internal array that maintains information about all semaphore sets on the system.</dd> 
<dt><b>SEM_STAT_ANY</b> (Linux-specific, since Linux 4.17)</dt> 
<dd>Return a <i>semid_ds</i> structure as for <b>SEM_STAT</b>. However, <i>sem_perm.mode</i> is not checked for read access for <i>semid</i> meaning that any user can employ this operation (just as any user may read <i>/proc/sysvipc/sem</i> to obtain the same information).</dd> 
<dt><b>GETALL</b></dt> 
<dd>Return <b>semval</b> (i.e., the current value) for all semaphores of the set into <i>arg.array</i>. The argument <i>semnum</i> is ignored. The calling process must have read permission on the semaphore set.</dd> 
<dt><b>GETNCNT</b></dt> 
<dd>Return the <b>semncnt</b> value for the <i>semnum</i>-th semaphore of the set (i.e., the number of processes waiting for the semaphore's value to increase). The calling process must have read permission on the semaphore set.</dd> 
<dt><b>GETPID</b></dt> 
<dd>Return the <b>sempid</b> value for the <i>semnum</i>-th semaphore of the set. This is the PID of the process that last performed an operation on that semaphore (but see VERSIONS). The calling process must have read permission on the semaphore set.</dd> 
<dt><b>GETVAL</b></dt> 
<dd>Return <b>semval</b> (i.e., the semaphore value) for the <i>semnum</i>-th semaphore of the set. The calling process must have read permission on the semaphore set.</dd> 
<dt><b>GETZCNT</b></dt> 
<dd>Return the <b>semzcnt</b> value for the <i>semnum</i>-th semaphore of the set (i.e., the number of processes waiting for the semaphore value to become 0). The calling process must have read permission on the semaphore set.</dd> 
<dt><b>SETALL</b></dt> 
<dd>Set the <b>semval</b> values for all semaphores of the set using <i>arg.array</i>, updating also the <i>sem_ctime</i> member of the <i>semid_ds</i> structure associated with the set. Undo entries (see <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2)) are cleared for altered semaphores in all processes. If the changes to semaphore values would permit blocked <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) calls in other processes to proceed, then those processes are woken up. The argument <i>semnum</i> is ignored. The calling process must have alter (write) permission on the semaphore set.</dd> 
<dt><b>SETVAL</b></dt> 
<dd>Set the semaphore value (<b>semval</b>) to <i>arg.val</i> for the <i>semnum</i>-th semaphore of the set, updating also the <i>sem_ctime</i> member of the <i>semid_ds</i> structure associated with the set. Undo entries are cleared for altered semaphores in all processes. If the changes to semaphore values would permit blocked <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) calls in other processes to proceed, then those processes are woken up. The calling process must have alter permission on the semaphore set.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>semctl</b>() returns a nonnegative value depending on <i>op</i> as follows:</p>
<dl> 
<dt><b>GETNCNT</b></dt> 
<dd>the value of <b>semncnt</b>.</dd> 
<dt><b>GETPID</b></dt> 
<dd>the value of <b>sempid</b>.</dd> 
<dt><b>GETVAL</b></dt> 
<dd>the value of <b>semval</b>.</dd> 
<dt><b>GETZCNT</b></dt> 
<dd>the value of <b>semzcnt</b>.</dd> 
<dt><b>IPC_INFO</b></dt> 
<dd>the index of the highest used entry in the kernel's internal array recording information about all semaphore sets. (This information can be used with repeated <b>SEM_STAT</b> or <b>SEM_STAT_ANY</b> operations to obtain information about all semaphore sets on the system.)</dd> 
<dt><b>SEM_INFO</b></dt> 
<dd>as for <b>IPC_INFO</b>.</dd> 
<dt><b>SEM_STAT</b></dt> 
<dd>the identifier of the semaphore set whose index was given in <i>semid</i>.</dd> 
<dt><b>SEM_STAT_ANY</b></dt> 
<dd>as for <b>SEM_STAT</b>.</dd>
</dl>
<p>All other <i>op</i> values return 0 on success.</p>
<p>On failure, <b>semctl</b>() returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The argument <i>op</i> has one of the values <b>GETALL</b>, <b>GETPID</b>, <b>GETVAL</b>, <b>GETNCNT</b>, <b>GETZCNT</b>, <b>IPC_STAT</b>, <b>SEM_STAT</b>, <b>SEM_STAT_ANY</b>, <b>SETALL</b>, or <b>SETVAL</b> and the calling process does not have the required permissions on the semaphore set and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address pointed to by <i>arg.buf</i> or <i>arg.array</i> isn't accessible.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The semaphore set was removed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value for <i>op</i> or <i>semid</i>. Or: for a <b>SEM_STAT</b> operation, the index value specified in <i>semid</i> referred to an array slot that is currently unused.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>op</i> has the value <b>IPC_SET</b> or <b>IPC_RMID</b> but the effective user ID of the calling process is not the creator (as found in <i>sem_perm.cuid</i>) or the owner (as found in <i>sem_perm.uid</i>) of the semaphore set, and the process does not have the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The argument <i>op</i> has the value <b>SETALL</b> or <b>SETVAL</b> and the value to which <b>semval</b> is to be set (for some semaphore of the set) is less than 0 or greater than the implementation limit <b>SEMVMX</b>.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1 specifies the <i>sem_nsems</i> field of the <i>semid_ds</i> structure as having the type <i>unsigned short</i>, and the field is so defined on most other systems. It was also so defined on Linux 2.2 and earlier, but, since Linux 2.4, the field has the type <i>unsigned long</i>.</p> <h3>The sempid value</h3>
<p>POSIX.1 defines <i>sempid</i> as the &quot;process ID of [the] last operation&quot; on a semaphore, and explicitly notes that this value is set by a successful <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) call, with the implication that no other interface affects the <i>sempid</i> value.</p>
<p>While some implementations conform to the behavior specified in POSIX.1, others do not. (The fault here probably lies with POSIX.1 inasmuch as it likely failed to capture the full range of existing implementation behaviors.) Various other implementations also update <i>sempid</i> for the other operations that update the value of a semaphore: the <b>SETVAL</b> and <b>SETALL</b> operations, as well as the semaphore adjustments performed on process termination as a consequence of the use of the <b>SEM_UNDO</b> flag (see <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2)).</p>
<p>Linux also updates <i>sempid</i> for <b>SETVAL</b> operations and semaphore adjustments. However, somewhat inconsistently, up to and including Linux 4.5, the kernel did not update <i>sempid</i> for <b>SETALL</b> operations. This was rectified in Linux 4.6.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>Various fields in a <i>struct semid_ds</i> were typed as <i>short</i> under Linux 2.2 and have become <i>long</i> under Linux 2.4. To take advantage of this, a recompilation under glibc-2.1.91 or later should suffice. (The kernel distinguishes old and new calls by an <b>IPC_64</b> flag in <i>op</i>.)</p>
<p>In some earlier versions of glibc, the <i>semun</i> union was defined in <i>&lt;sys/sem.h&gt;</i>, but POSIX.1 requires that the caller define this union. On versions of glibc where this union is <i>not</i> defined, the macro <b>_SEM_SEMUN_UNDEFINED</b> is defined in <i>&lt;sys/sem.h&gt;</i>.</p> <h2>NOTES</h2>
<p>The <b>IPC_INFO</b>, <b>SEM_STAT</b>, and <b>SEM_INFO</b> operations are used by the <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1) program to provide information on allocated resources. In the future these may modified or moved to a <i>/proc</i> filesystem interface.</p>
<p>The following system limit on semaphore sets affects a <b>semctl</b>() call:</p>
<dl> 
<dt><b>SEMVMX</b></dt> 
<dd>Maximum value for <b>semval</b>: implementation dependent (32767).</dd>
</dl>
<p>For greater portability, it is best to always call <b>semctl</b>() with four arguments.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipc/">ipc</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>

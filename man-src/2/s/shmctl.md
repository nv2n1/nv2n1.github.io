---

title: "shmctl(2)"
name: "shmctl"
section: "2"
letter: "s"
url: "/docs/linux/man/2-shmctl/"
description: "shmctl – System V shared memory control"
---

<p>shmctl – System V shared memory control</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
int shmctl(int shmid, int op, struct shmid_ds *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>shmctl</b>() performs the control operation specified by <i>op</i> on the System V shared memory segment whose identifier is given in <i>shmid</i>.</p>
<p>The <i>buf</i> argument is a pointer to a <i>shmid_ds</i> structure, defined in <i>&lt;sys/shm.h&gt;</i> as follows:</p>

<pre>struct shmid_ds {
    struct ipc_perm shm_perm;    /* Ownership and permissions */
    size_t          shm_segsz;   /* Size of segment (bytes) */
    time_t          shm_atime;   /* Last attach time */
    time_t          shm_dtime;   /* Last detach time */
    time_t          shm_ctime;   /* Creation time/time of last
                                    modification via shmctl() */
    pid_t           shm_cpid;    /* PID of creator */
    pid_t           shm_lpid;    /* PID of last shmat(2)/shmdt(2) */
    shmatt_t        shm_nattch;  /* # of current attaches */
    ...
};
</pre><p>The fields of the <i>shmid_ds</i> structure are as follows:</p>
<dl> 
<dt><i>shm_perm</i></dt> 
<dd>This is an <i>ipc_perm</i> structure (see below) that specifies the access permissions on the shared memory segment.</dd> 
<dt><i>shm_segsz</i></dt> 
<dd>Size in bytes of the shared memory segment.</dd> 
<dt><i>shm_atime</i></dt> 
<dd>Time of the last <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2) system call that attached this segment.</dd> 
<dt><i>shm_dtime</i></dt> 
<dd>Time of the last <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2) system call that detached tgis segment.</dd> 
<dt><i>shm_ctime</i></dt> 
<dd>Time of creation of segment or time of the last <b>shmctl</b>() <b>IPC_SET</b> operation.</dd> 
<dt><i>shm_cpid</i></dt> 
<dd>ID of the process that created the shared memory segment.</dd> 
<dt><i>shm_lpid</i></dt> 
<dd>ID of the last process that executed a <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2) or <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2) system call on this segment.</dd> 
<dt><i>shm_nattch</i></dt> 
<dd>Number of processes that have this segment attached.</dd>
</dl>
<p>The <i>ipc_perm</i> structure is defined as follows (the highlighted fields are settable using <b>IPC_SET</b>):</p>

<pre>struct ipc_perm {
    key_t          __key;    /* Key supplied to shmget(2) */
    uid_t          <b>uid</b>;      /* Effective UID of owner */
    gid_t          <b>gid</b>;      /* Effective GID of owner */
    uid_t          cuid;     /* Effective UID of creator */
    gid_t          cgid;     /* Effective GID of creator */
    unsigned short <b>mode</b>;     /* <b>Permissions</b> + SHM_DEST and
                                SHM_LOCKED flags */
    unsigned short __seq;    /* Sequence number */
};
</pre><p>The least significant 9 bits of the <i>mode</i> field of the <i>ipc_perm</i> structure define the access permissions for the shared memory segment. The permission bits are as follows:</p>
<table> <tr> <td>0400</td> <td>Read by user</td> </tr> <tr> <td>0200</td> <td>Write by user</td> </tr> <tr> <td>0040</td> <td>Read by group</td> </tr> <tr> <td>0020</td> <td>Write by group</td> </tr> <tr> <td>0004</td> <td>Read by others</td> </tr> <tr> <td>0002</td> <td>Write by others</td> </tr>
</table>
<p>Bits 0100, 0010, and 0001 (the execute bits) are unused by the system. (It is not necessary to have execute permission on a segment in order to perform a <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2) call with the <b>SHM_EXEC</b> flag.)</p>
<p>Valid values for <i>op</i> are:</p>
<dl> 
<dt><b>IPC_STAT</b></dt> 
<dd>Copy information from the kernel data structure associated with <i>shmid</i> into the <i>shmid_ds</i> structure pointed to by <i>buf</i>. The caller must have read permission on the shared memory segment.</dd> 
<dt><b>IPC_SET</b></dt> 
<dd>Write the values of some members of the <i>shmid_ds</i> structure pointed to by <i>buf</i> to the kernel data structure associated with this shared memory segment, updating also its <i>shm_ctime</i> member.</dd>
<dd>The following fields are updated: <i>shm_perm.uid</i>, <i>shm_perm.gid</i>, and (the least significant 9 bits of) <i>shm_perm.mode</i>.</dd> 
 
<dd>The effective UID of the calling process must match the owner (<i>shm_perm.uid</i>) or creator (<i>shm_perm.cuid</i>) of the shared memory segment, or the caller must be privileged.</dd></dl>
<dl> 
<dt><b>IPC_RMID</b></dt> 
<dd>Mark the segment to be destroyed. The segment will actually be destroyed only after the last process detaches it (i.e., when the <i>shm_nattch</i> member of the associated structure <i>shmid_ds</i> is zero). The caller must be the owner or creator of the segment, or be privileged. The <i>buf</i> argument is ignored.</dd>
<dd>If a segment has been marked for destruction, then the (nonstandard) <b>SHM_DEST</b> flag of the <i>shm_perm.mode</i> field in the associated data structure retrieved by <b>IPC_STAT</b> will be set.</dd> 
 
<dd>The caller <i>must</i> ensure that a segment is eventually destroyed; otherwise its pages that were faulted in will remain in memory or swap.</dd> 
 
<dd>See also the description of <i>/proc/sys/kernel/shm_rmid_forced</i> in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</dd></dl>
<dl> 
<dt><b>IPC_INFO</b> (Linux-specific)</dt> 
<dd>Return information about system-wide shared memory limits and parameters in the structure pointed to by <i>buf</i>. This structure is of type <i>shminfo</i> (thus, a cast is required), defined in <i>&lt;sys/shm.h&gt;</i> if the <b>_GNU_SOURCE</b> feature test macro is defined:</dd>
<dd><pre>struct shminfo {
    unsigned long shmmax; /* Maximum segment size */
    unsigned long shmmin; /* Minimum segment size;
                             always 1 */
    unsigned long shmmni; /* Maximum number of segments */
    unsigned long shmseg; /* Maximum number of segments
                             that a process can attach;
                             unused within kernel */
    unsigned long shmall; /* Maximum number of pages of
                             shared memory, system-wide */
};
    </pre> </dd> 
 
<dd>The <i>shmmni</i>, <i>shmmax</i>, and <i>shmall</i> settings can be changed via <i>/proc</i> files of the same name; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for details.</dd></dl>
<dl> 
<dt><b>SHM_INFO</b> (Linux-specific)</dt> 
<dd>Return a <i>shm_info</i> structure whose fields contain information about system resources consumed by shared memory. This structure is defined in <i>&lt;sys/shm.h&gt;</i> if the <b>_GNU_SOURCE</b> feature test macro is defined:</dd>
<dd><pre>struct shm_info {
    int           used_ids; /* # of currently existing
                               segments */
    unsigned long shm_tot;  /* Total number of shared
                               memory pages */
    unsigned long shm_rss;  /* # of resident shared
                               memory pages */
    unsigned long shm_swp;  /* # of swapped shared
                               memory pages */
    unsigned long swap_attempts;
                            /* Unused since Linux 2.4 */
    unsigned long swap_successes;
                            /* Unused since Linux 2.4 */
};
    </pre> </dd></dl>
<dl> 
<dt><b>SHM_STAT</b> (Linux-specific)</dt> 
<dd>Return a <i>shmid_ds</i> structure as for <b>IPC_STAT</b>. However, the <i>shmid</i> argument is not a segment identifier, but instead an index into the kernel's internal array that maintains information about all shared memory segments on the system.</dd> 
<dt><b>SHM_STAT_ANY</b> (Linux-specific, since Linux 4.17)</dt> 
<dd>Return a <i>shmid_ds</i> structure as for <b>SHM_STAT</b>. However, <i>shm_perm.mode</i> is not checked for read access for <i>shmid</i>, meaning that any user can employ this operation (just as any user may read <i>/proc/sysvipc/shm</i> to obtain the same information).</dd>
</dl>
<p>The caller can prevent or allow swapping of a shared memory segment with the following <i>op</i> values:</p>
<dl> 
<dt><b>SHM_LOCK</b> (Linux-specific)</dt> 
<dd>Prevent swapping of the shared memory segment. The caller must fault in any pages that are required to be present after locking is enabled. If a segment has been locked, then the (nonstandard) <b>SHM_LOCKED</b> flag of the <i>shm_perm.mode</i> field in the associated data structure retrieved by <b>IPC_STAT</b> will be set.</dd> 
<dt><b>SHM_UNLOCK</b> (Linux-specific)</dt> 
<dd>Unlock the segment, allowing it to be swapped out.</dd>
</dl>
<p>Before Linux 2.6.10, only a privileged process could employ <b>SHM_LOCK</b> and <b>SHM_UNLOCK</b>. Since Linux 2.6.10, an unprivileged process can employ these operations if its effective UID matches the owner or creator UID of the segment, and (for <b>SHM_LOCK</b>) the amount of memory to be locked falls within the <b>RLIMIT_MEMLOCK</b> resource limit (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>A successful <b>IPC_INFO</b> or <b>SHM_INFO</b> operation returns the index of the highest used entry in the kernel's internal array recording information about all shared memory segments. (This information can be used with repeated <b>SHM_STAT</b> or <b>SHM_STAT_ANY</b> operations to obtain information about all shared memory segments on the system.) A successful <b>SHM_STAT</b> operation returns the identifier of the shared memory segment whose index was given in <i>shmid</i>. Other operations return 0 on success.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd><b>IPC_STAT</b> or <b>SHM_STAT</b> is requested and <i>shm_perm.mode</i> does not allow read access for <i>shmid</i>, and the calling process does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The argument <i>op</i> has value <b>IPC_SET</b> or <b>IPC_STAT</b> but the address pointed to by <i>buf</i> isn't accessible.</dd> 
<dt><b>EIDRM</b></dt> 
<dd><i>shmid</i> points to a removed identifier.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>shmid</i> is not a valid identifier, or <i>op</i> is not a valid operation. Or: for a <b>SHM_STAT</b> or <b>SHM_STAT_ANY</b> operation, the index value specified in <i>shmid</i> referred to an array slot that is currently unused.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(Since Linux 2.6.9), <b>SHM_LOCK</b> was specified and the size of the to-be-locked segment would mean that the total bytes in locked shared memory segments would exceed the limit for the real user ID of the calling process. This limit is defined by the <b>RLIMIT_MEMLOCK</b> soft resource limit (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)).</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd><b>IPC_STAT</b> is attempted, and the GID or UID value is too large to be stored in the structure pointed to by <i>buf</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd><b>IPC_SET</b> or <b>IPC_RMID</b> is attempted, and the effective user ID of the calling process is not that of the creator (found in <i>shm_perm.cuid</i>), or the owner (found in <i>shm_perm.uid</i>), and the process was not privileged (Linux: did not have the <b>CAP_SYS_ADMIN</b> capability).</dd>
<dd>Or (before Linux 2.6.9), <b>SHM_LOCK</b> or <b>SHM_UNLOCK</b> was specified, but the process was not privileged (Linux: did not have the <b>CAP_IPC_LOCK</b> capability). (Since Linux 2.6.9, this error can also occur if the <b>RLIMIT_MEMLOCK</b> is 0 and the caller is not privileged.)</dd></dl> <h2>VERSIONS</h2>
<p>Linux permits a process to attach (<b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2)) a shared memory segment that has already been marked for deletion using <i>shmctl(IPC_RMID)</i>. This feature is not available on other UNIX implementations; portable applications should avoid relying on it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>Various fields in a <i>struct shmid_ds</i> were typed as <i>short</i> under Linux 2.2 and have become <i>long</i> under Linux 2.4. To take advantage of this, a recompilation under glibc-2.1.91 or later should suffice. (The kernel distinguishes old and new calls by an <b>IPC_64</b> flag in <i>op</i>.)</p> <h2>NOTES</h2>
<p>The <b>IPC_INFO</b>, <b>SHM_STAT</b>, and <b>SHM_INFO</b> operations are used by the <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1) program to provide information on allocated resources. In the future, these may modified or moved to a <i>/proc</i> filesystem interface.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>

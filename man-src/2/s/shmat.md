---

title: "shmat(2)"
name: "shmat"
section: "2"
letter: "s"
url: "/docs/linux/man/2-shmat/"
description: "shmat, shmdt – System V shared memory operations"
---

<p>shmat, shmdt – System V shared memory operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
void *shmat(int shmid, const void *_Nullable shmaddr, int shmflg);
int shmdt(const void *shmaddr);</code></pre><h2>DESCRIPTION</h2> <h3>shmat()</h3>
<p><b>shmat</b>() attaches the System V shared memory segment identified by <i>shmid</i> to the address space of the calling process. The attaching address is specified by <i>shmaddr</i> with one of the following criteria:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>shmaddr</i> is NULL, the system chooses a suitable (unused) page-aligned address to attach the segment.</dd> 
<dt>•</dt> 
<dd>If <i>shmaddr</i> isn't NULL and <b>SHM_RND</b> is specified in <i>shmflg</i>, the attach occurs at the address equal to <i>shmaddr</i> rounded down to the nearest multiple of <b>SHMLBA</b>.</dd> 
<dt>•</dt> 
<dd>Otherwise, <i>shmaddr</i> must be a page-aligned address at which the attach occurs.</dd>
</dl>
<p>In addition to <b>SHM_RND</b>, the following flags may be specified in the <i>shmflg</i> bit-mask argument:</p>
<dl> 
<dt><b>SHM_EXEC</b> (Linux-specific; since Linux 2.6.9)</dt> 
<dd>Allow the contents of the segment to be executed. The caller must have execute permission on the segment.</dd> 
<dt><b>SHM_RDONLY</b></dt> 
<dd>Attach the segment for read-only access. The process must have read permission for the segment. If this flag is not specified, the segment is attached for read and write access, and the process must have read and write permission for the segment. There is no notion of a write-only shared memory segment.</dd> 
<dt><b>SHM_REMAP</b> (Linux-specific)</dt> 
<dd>This flag specifies that the mapping of the segment should replace any existing mapping in the range starting at <i>shmaddr</i> and continuing for the size of the segment. (Normally, an <b>EINVAL</b> error would result if a mapping already exists in this address range.) In this case, <i>shmaddr</i> must not be NULL.</dd>
</dl>
<p>The <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2) value of the calling process is not altered by the attach. The segment will automatically be detached at process exit. The same segment may be attached as a read and as a read-write one, and more than once, in the process's address space.</p>
<p>A successful <b>shmat</b>() call updates the members of the <i>shmid_ds</i> structure (see <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2)) associated with the shared memory segment as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>shm_atime</i> is set to the current time.</dd> 
<dt>•</dt> 
<dd><i>shm_lpid</i> is set to the process-ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>shm_nattch</i> is incremented by one.</dd>
</dl> <h3>shmdt()</h3>
<p><b>shmdt</b>() detaches the shared memory segment located at the address specified by <i>shmaddr</i> from the address space of the calling process. The to-be-detached segment must be currently attached with <i>shmaddr</i> equal to the value returned by the attaching <b>shmat</b>() call.</p>
<p>On a successful <b>shmdt</b>() call, the system updates the members of the <i>shmid_ds</i> structure associated with the shared memory segment as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>shm_dtime</i> is set to the current time.</dd> 
<dt>•</dt> 
<dd><i>shm_lpid</i> is set to the process-ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>shm_nattch</i> is decremented by one. If it becomes 0 and the segment is marked for deletion, the segment is deleted.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>shmat</b>() returns the address of the attached shared memory segment; on error, <i>(void *) -1</i> is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>shmdt</b>() returns 0; on error -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>shmat</b>() can fail with one of the following errors:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have the required permissions for the requested attach type, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EIDRM</b></dt> 
<dd><i>shmid</i> points to a removed identifier.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>shmid</i> value, unaligned (i.e., not page-aligned and <b>SHM_RND</b> was not specified) or invalid <i>shmaddr</i> value, or can't attach segment at <i>shmaddr</i>, or <b>SHM_REMAP</b> was specified and <i>shmaddr</i> was NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Could not allocate memory for the descriptor or for the page tables.</dd>
</dl>
<p><b>shmdt</b>() can fail with one of the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>There is no shared memory segment attached at <i>shmaddr</i>; or, <i>shmaddr</i> is not aligned on a page boundary.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>In SVID 3 (or perhaps earlier), the type of the <i>shmaddr</i> argument was changed from <i>char *</i> into <i>const void *</i>, and the returned type of <b>shmat</b>() from <i>char *</i> into <i>void *</i>.</p>
<p>POSIX.1-2024 changed the error code from <i>(void *) -1</i> to <b>SHM_FAILED</b>.</p> <h2>NOTES</h2>
<p>After a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the child inherits the attached shared memory segments.</p>
<p>After an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), all attached shared memory segments are detached from the process.</p>
<p>Upon <b>_exit</b>(3), all attached shared memory segments are detached from the process.</p>
<p>Using <b>shmat</b>() with <i>shmaddr</i> equal to NULL is the preferred, portable way of attaching a shared memory segment. Be aware that the shared memory segment attached in this way may be attached at different addresses in different processes. Therefore, any pointers maintained within the shared memory must be made relative (typically to the starting address of the segment), rather than absolute.</p>
<p>On Linux, it is possible to attach a shared memory segment even if it is already marked to be deleted. However, POSIX.1 does not specify this behavior and many other implementations do not support it.</p>
<p>The following system parameter affects <b>shmat</b>():</p>
<dl> 
<dt><b>SHMLBA</b></dt> 
<dd>Segment low boundary address multiple. When explicitly specifying an attach address in a call to <b>shmat</b>(), the caller should ensure that the address is a multiple of this value. This is necessary on some architectures, in order either to ensure good CPU cache performance or to ensure that different attaches of the same segment have consistent views within the CPU cache. <b>SHMLBA</b> is normally some multiple of the system page size. (On many Linux architectures, <b>SHMLBA</b> is the same as the system page size.)</dd>
</dl>
<p>The implementation places no intrinsic per-process limit on the number of shared memory segments (<b>SHMSEG</b>).</p> <h2>EXAMPLES</h2>
<p>The two programs shown below exchange a string using a shared memory segment. Further details about the programs are given below. First, we show a shell session demonstrating their use.</p>
<p>In one terminal window, we run the &quot;reader&quot; program, which creates a System V shared memory segment and a System V semaphore set. The program prints out the IDs of the created objects, and then waits for the semaphore to change value.</p>

<pre>$<b> ./svshm_string_read</b>;
shmid = 1114194
semid = 15
</pre><p>In another terminal window, we run the &quot;writer&quot; program. The &quot;writer&quot; program takes three command-line arguments: the IDs of the shared memory segment and semaphore set created by the &quot;reader&quot;, and a string. It attaches the existing shared memory segment, copies the string to the shared memory, and modifies the semaphore value.</p>

<pre>$<b> ./svshm_string_write 1114194 15 'Hello, world'</b>;
</pre><p>Returning to the terminal where the &quot;reader&quot; is running, we see that the program has ceased waiting on the semaphore and has printed the string that was copied into the shared memory segment by the writer:</p>

<pre>Hello, world
</pre><h3>Program source: svshm_string.h</h3>
<p>The following header file is included by the &quot;reader&quot; and &quot;writer&quot; programs:</p>

<pre>/* svshm_string.h
   Licensed under GNU General Public License v2 or later.
*/
#ifndef SVSHM_STRING_H
#define SVSHM_STRING_H
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/sem.h&gt;
union semun {                   /* Used in calls to semctl() */
    int                 val;
    struct semid_ds     *buf;
    unsigned short      *array;
#if defined(__linux__)
    struct seminfo      *__buf;
#endif
};
#define MEM_SIZE 4096
#endif  // include guard
</pre><h3>Program source: svshm_string_read.c</h3>
<p>The &quot;reader&quot; program creates a shared memory segment and a semaphore set containing one semaphore. It then attaches the shared memory object into its address space and initializes the semaphore value to 1. Finally, the program waits for the semaphore value to become 0, and afterwards prints the string that has been copied into the shared memory segment by the &quot;writer&quot;.</p>

<pre>/* svshm_string_read.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ipc.h&gt;
#include &lt;sys/sem.h&gt;
#include &lt;sys/shm.h&gt;
#include &quot;svshm_string.h&quot;
int
main(void)
{
    int            semid, shmid;
    char           *addr;
    union semun    arg, dummy;
    struct sembuf  sop;
    /* Create shared memory and semaphore set containing one
       semaphore.  */
    shmid = shmget(IPC_PRIVATE, MEM_SIZE, IPC_CREAT | 0600);
    if (shmid == -1)
        err(EXIT_FAILURE, &quot;shmget&quot;);
    semid = semget(IPC_PRIVATE, 1, IPC_CREAT | 0600);
    if (semid == -1)
        err(EXIT_FAILURE, &quot;semget&quot;);
    /* Attach shared memory into our address space.  */
    addr = shmat(shmid, NULL, SHM_RDONLY);
    if (addr == (void *) -1)
        err(EXIT_FAILURE, &quot;shmat&quot;);
    /* Initialize semaphore 0 in set with value 1.  */
    arg.val = 1;
    if (semctl(semid, 0, SETVAL, arg) == -1)
        err(EXIT_FAILURE, &quot;semctl&quot;);
    printf(&quot;shmid = %d\n&quot;, shmid);
    printf(&quot;semid = %d\n&quot;, semid);
    /* Wait for semaphore value to become 0.  */
    sop.sem_num = 0;
    sop.sem_op = 0;
    sop.sem_flg = 0;
    if (semop(semid, &amp;sop, 1) == -1)
        err(EXIT_FAILURE, &quot;semop&quot;);
    /* Print the string from shared memory.  */
    printf(&quot;%s\n&quot;, addr);
    /* Remove shared memory and semaphore set.  */
    if (shmctl(shmid, IPC_RMID, NULL) == -1)
        err(EXIT_FAILURE, &quot;shmctl&quot;);
    if (semctl(semid, 0, IPC_RMID, dummy) == -1)
        err(EXIT_FAILURE, &quot;semctl&quot;);
    exit(EXIT_SUCCESS);
}
</pre><h3>Program source: svshm_string_write.c</h3>
<p>The writer program takes three command-line arguments: the IDs of the shared memory segment and semaphore set that have already been created by the &quot;reader&quot;, and a string. It attaches the shared memory segment into its address space, and then decrements the semaphore value to 0 in order to inform the &quot;reader&quot; that it can now examine the contents of the shared memory.</p>

<pre>/* svshm_string_write.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/sem.h&gt;
#include &lt;sys/shm.h&gt;
#include &quot;svshm_string.h&quot;
int
main(int argc, char *argv[])
{
    int            semid, shmid;
    char           *addr;
    size_t         size;
    struct sembuf  sop;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s shmid semid string\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    size = strlen(argv[3]) + 1;  /* +1 to include trailing '\0' */
    if (size &gt; MEM_SIZE) {
        fprintf(stderr, &quot;String is too big!\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Get object IDs from command-line.  */
    shmid = atoi(argv[1]);
    semid = atoi(argv[2]);
    /* Attach shared memory into our address space and copy string
       (including trailing null byte) into memory.  */
    addr = shmat(shmid, NULL, 0);
    if (addr == (void *) -1)
        err(EXIT_FAILURE, &quot;shmat&quot;);
    memcpy(addr, argv[3], size);
    /* Decrement semaphore to 0.  */
    sop.sem_num = 0;
    sop.sem_op = -1;
    sop.sem_flg = 0;
    if (semop(semid, &amp;sop, 1) == -1)
        err(EXIT_FAILURE, &quot;semop&quot;);
    exit(EXIT_SUCCESS);
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>

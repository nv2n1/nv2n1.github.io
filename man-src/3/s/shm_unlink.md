---
title: "shm_unlink(3)"
name: "shm_unlink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shm_unlink/"
description: "shm_open, shm_unlink – create/open or unlink POSIX shared memory objects"
---

<p>shm_open, shm_unlink – create/open or unlink POSIX shared memory objects</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
#include &lt;sys/stat.h&gt;        /* For mode constants */
#include &lt;fcntl.h&gt;           /* For O_* constants */
int shm_open(const char *name, int oflag, mode_t mode);
int shm_unlink(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>shm_open</b>() creates and opens a new, or opens an existing, POSIX shared memory object. A POSIX shared memory object is in effect a handle which can be used by unrelated processes to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) the same region of shared memory. The <b>shm_unlink</b>() function performs the converse operation, removing an object previously created by <b>shm_open</b>().</p>
<p>The operation of <b>shm_open</b>() is analogous to that of <b><a href="/docs/linux/man/2-open/">open</a></b>(2). <i>name</i> specifies the shared memory object to be created or opened. For portable use, a shared memory object should be identified by a name of the form <i>/somename</i>; that is, a null-terminated string of up to <b>NAME_MAX</b> (i.e., 255) characters consisting of an initial slash, followed by one or more characters, none of which are slashes.</p>
<p><i>oflag</i> is a bit mask created by ORing together exactly one of <b>O_RDONLY</b> or <b>O_RDWR</b> and any of the other flags listed here:</p>
<dl> 
<dt><b>O_RDONLY</b></dt> 
<dd>Open the object for read access. A shared memory object opened in this way can be <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)ed only for read (<b>PROT_READ</b>) access.</dd> 
<dt><b>O_RDWR</b></dt> 
<dd>Open the object for read-write access.</dd> 
<dt><b>O_CREAT</b></dt> 
<dd>Create the shared memory object if it does not exist. The user and group ownership of the object are taken from the corresponding effective IDs of the calling process, and the object's permission bits are set according to the low-order 9 bits of <i>mode</i>, except that those bits set in the process file mode creation mask (see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)) are cleared for the new object. A set of macro constants which can be used to define <i>mode</i> is listed in <b><a href="/docs/linux/man/2-open/">open</a></b>(2). (Symbolic definitions of these constants can be obtained by including <i>&lt;sys/stat.h&gt;</i>.)</dd>
<dd>A new shared memory object initially has zero length—the size of the object can be set using <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2). The newly allocated bytes of a shared memory object are automatically initialized to 0.</dd></dl>
<dl> 
<dt><b>O_EXCL</b></dt> 
<dd>If <b>O_CREAT</b> was also specified, and a shared memory object with the given <i>name</i> already exists, return an error. The check for the existence of the object, and its creation if it does not exist, are performed atomically.</dd> 
<dt><b>O_TRUNC</b></dt> 
<dd>If the shared memory object already exists, truncate it to zero bytes.</dd>
</dl>
<p>Definitions of these flag values can be obtained by including <i>&lt;fcntl.h&gt;</i>.</p>
<p>On successful completion <b>shm_open</b>() returns a new file descriptor referring to the shared memory object. This file descriptor is guaranteed to be the lowest-numbered file descriptor not previously opened within the process. The <b>FD_CLOEXEC</b> flag (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) is set for the file descriptor.</p>
<p>The file descriptor is normally used in subsequent calls to <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) (for a newly created object) and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). After a call to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) the file descriptor may be closed without affecting the memory mapping.</p>
<p>The operation of <b>shm_unlink</b>() is analogous to <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2): it removes a shared memory object name, and, once all processes have unmapped the object, deallocates and destroys the contents of the associated memory region. After a successful <b>shm_unlink</b>(), attempts to <b>shm_open</b>() an object with the same <i>name</i> fail (unless <b>O_CREAT</b> was specified, in which case a new, distinct object is created).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>shm_open</b>() returns a file descriptor (a nonnegative integer). On success, <b>shm_unlink</b>() returns 0. On failure, both functions return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Permission to <b>shm_unlink</b>() the shared memory object was denied.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Permission was denied to <b>shm_open</b>() <i>name</i> in the specified <i>mode</i>, or <b>O_TRUNC</b> was specified and the caller does not have write permission on the object.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>Both <b>O_CREAT</b> and <b>O_EXCL</b> were specified to <b>shm_open</b>() and the shared memory object specified by <i>name</i> already exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>name</i> argument to <b>shm_open</b>() was invalid.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of <i>name</i> exceeds <b>PATH_MAX</b>.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>An attempt was made to <b>shm_open</b>() a <i>name</i> that did not exist, and <b>O_CREAT</b> was not specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>An attempt was to made to <b>shm_unlink</b>() a <i>name</i> that does not exist.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>shm_open (), shm_unlink ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX leaves the behavior of the combination of <b>O_RDONLY</b> and <b>O_TRUNC</b> unspecified. On Linux, this will successfully truncate an existing shared memory object—this may not be so on other UNIX systems.</p>
<p>The POSIX shared memory object implementation on Linux makes use of a dedicated <b>tmpfs</b>(5) filesystem that is normally mounted under <i>/dev/shm</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p>
<p>POSIX.1-2001 says that the group ownership of a newly created shared memory object is set to either the calling process's effective group ID or &quot;a system default group ID&quot;. POSIX.1-2008 says that the group ownership may be set to either the calling process's effective group ID or, if the object is visible in the filesystem, the group ID of the parent directory.</p> <h2>EXAMPLES</h2>
<p>The programs below employ POSIX shared memory and POSIX unnamed semaphores to exchange a piece of data. The &quot;bounce&quot; program (which must be run first) raises the case of a string that is placed into the shared memory by the &quot;send&quot; program. Once the data has been modified, the &quot;send&quot; program then prints the contents of the modified shared memory. An example execution of the two programs is the following:</p>

<pre>$<b> ./pshm_ucase_bounce /myshm &amp;</b>
[1] 270171
$<b> ./pshm_ucase_send /myshm hello</b>;
HELLO
</pre><p>Further detail about these programs is provided below.</p> <h3>Program source: pshm_ucase.h</h3>
<p>The following header file is included by both programs below. Its primary purpose is to define a structure that will be imposed on the memory object that is shared between the two programs.</p>

<pre>#ifndef PSHM_UCASE_H
#define PSHM_UCASE_H
#include &lt;err.h&gt;
#include &lt;semaphore.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#define BUF_SIZE 1024   /* Maximum size for exchanged string */
/* Define a structure that will be imposed on the shared
   memory object */
struct shmbuf {
    sem_t  sem1;            /* POSIX unnamed semaphore */
    sem_t  sem2;            /* POSIX unnamed semaphore */
    size_t cnt;             /* Number of bytes used in 'buf' */
    char   buf[BUF_SIZE];   /* Data being transferred */
};
#endif  // include guard
</pre><h3>Program source: pshm_ucase_bounce.c</h3>
<p>The &quot;bounce&quot; program creates a new shared memory object with the name given in its command-line argument and sizes the object to match the size of the <i>shmbuf</i> structure defined in the header file. It then maps the object into the process's address space, and initializes two POSIX semaphores inside the object to 0.</p>
<p>After the &quot;send&quot; program has posted the first of the semaphores, the &quot;bounce&quot; program upper cases the data that has been placed in the memory by the &quot;send&quot; program and then posts the second semaphore to tell the &quot;send&quot; program that it may now access the shared memory.</p>

<pre>/* pshm_ucase_bounce.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;ctype.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;unistd.h&gt;
#include &quot;pshm_ucase.h&quot;
int
main(int argc, char *argv[])
{
    int            fd;
    char           *shmpath;
    struct shmbuf  *shmp;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s /shm-path\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    shmpath = argv[1];
    /* Create shared memory object and set its size to the size
       of our structure.  */
    fd = shm_open(shmpath, O_CREAT | O_EXCL | O_RDWR, 0600);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;shm_open&quot;);
    if (ftruncate(fd, sizeof(struct shmbuf)) == -1)
        err(EXIT_FAILURE, &quot;ftruncate&quot;);
    /* Map the object into the caller's address space.  */
    shmp = mmap(NULL, sizeof(*shmp), PROT_READ | PROT_WRITE,
                MAP_SHARED, fd, 0);
    if (shmp == MAP_FAILED)
        err(EXIT_FAILURE, &quot;mmap&quot;);
    /* Initialize semaphores as process-shared, with value 0.  */
    if (sem_init(&amp;shmp-&gt;sem1, 1, 0) == -1)
        err(EXIT_FAILURE, &quot;sem_init-sem1&quot;);
    if (sem_init(&amp;shmp-&gt;sem2, 1, 0) == -1)
        err(EXIT_FAILURE, &quot;sem_init-sem2&quot;);
    /* Wait for 'sem1' to be posted by peer before touching
       shared memory.  */
    if (sem_wait(&amp;shmp-&gt;sem1) == -1)
        err(EXIT_FAILURE, &quot;sem_wait&quot;);
    /* Convert data in shared memory into upper case.  */
    for (size_t j = 0; j &lt; shmp-&gt;cnt; j++)
        shmp-&gt;buf[j] = toupper((unsigned char) shmp-&gt;buf[j]);
    /* Post 'sem2' to tell the peer that it can now
       access the modified data in shared memory.  */
    if (sem_post(&amp;shmp-&gt;sem2) == -1)
        err(EXIT_FAILURE, &quot;sem_post&quot;);
    /* Unlink the shared memory object.  Even if the peer process
       is still using the object, this is okay.  The object will
       be removed only after all open references are closed.  */
    shm_unlink(shmpath);
    exit(EXIT_SUCCESS);
}
</pre><h3>Program source: pshm_ucase_send.c</h3>
<p>The &quot;send&quot; program takes two command-line arguments: the pathname of a shared memory object previously created by the &quot;bounce&quot; program and a string that is to be copied into that object.</p>
<p>The program opens the shared memory object and maps the object into its address space. It then copies the data specified in its second argument into the shared memory, and posts the first semaphore, which tells the &quot;bounce&quot; program that it can now access that data. After the &quot;bounce&quot; program posts the second semaphore, the &quot;send&quot; program prints the contents of the shared memory on standard output.</p>

<pre>/* pshm_ucase_send.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;fcntl.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;unistd.h&gt;
#include &quot;pshm_ucase.h&quot;
int
main(int argc, char *argv[])
{
    int            fd;
    char           *shmpath, *string;
    size_t         len;
    struct shmbuf  *shmp;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s /shm-path string\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    shmpath = argv[1];
    string = argv[2];
    len = strlen(string);
    if (len &gt; BUF_SIZE) {
        fprintf(stderr, &quot;String is too long\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Open the existing shared memory object and map it
       into the caller's address space.  */
    fd = shm_open(shmpath, O_RDWR, 0);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;shm_open&quot;);
    shmp = mmap(NULL, sizeof(*shmp), PROT_READ | PROT_WRITE,
                MAP_SHARED, fd, 0);
    if (shmp == MAP_FAILED)
        err(EXIT_FAILURE, &quot;mmap&quot;);
    /* Copy data into the shared memory object.  */
    shmp-&gt;cnt = len;
    memcpy(&amp;shmp-&gt;buf, string, len);
    /* Tell peer that it can now access shared memory.  */
    if (sem_post(&amp;shmp-&gt;sem1) == -1)
        err(EXIT_FAILURE, &quot;sem_post&quot;);
    /* Wait until peer says that it has finished accessing
       the shared memory.  */
    if (sem_wait(&amp;shmp-&gt;sem2) == -1)
        err(EXIT_FAILURE, &quot;sem_wait&quot;);
    /* Write modified data in shared memory to standard output.  */
    if (write(STDOUT_FILENO, &amp;shmp-&gt;buf, len) == -1)
        err(EXIT_FAILURE, &quot;write&quot;);
    if (write(STDOUT_FILENO, &quot;\n&quot;, 1) == -1)
        err(EXIT_FAILURE, &quot;write&quot;);
    exit(EXIT_SUCCESS);
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2), <b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), <b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7)</p>

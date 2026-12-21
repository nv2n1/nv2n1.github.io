---

title: "pkey_mprotect(2)"
name: "pkey_mprotect"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pkey_mprotect/"
description: "mprotect, pkey_mprotect – set protection on a region of memory"
---

<p>mprotect, pkey_mprotect – set protection on a region of memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mprotect(size_t size;
             void addr[size], size_t size, int prot);
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sys/mman.h&gt;
int pkey_mprotect(size_t size;
             void addr[size], size_t size, int prot, int pkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>mprotect</b>() changes the access protections for the calling process's memory pages containing any part of the address range in the interval [<i>addr</i>, <i>addr</i>+<i>size</i>-1]. <i>addr</i> must be aligned to a page boundary.</p>
<p>If the calling process tries to access memory in a manner that violates the protections, then the kernel generates a <b>SIGSEGV</b> signal for the process.</p>
<p><i>prot</i> is a combination of the following access flags: <b>PROT_NONE</b> or a bitwise OR of the other values in the following list:</p>
<dl> 
<dt><b>PROT_NONE</b></dt> 
<dd>The memory cannot be accessed at all.</dd> 
<dt><b>PROT_READ</b></dt> 
<dd>The memory can be read.</dd> 
<dt><b>PROT_WRITE</b></dt> 
<dd>The memory can be modified.</dd> 
<dt><b>PROT_EXEC</b></dt> 
<dd>The memory can be executed.</dd> 
<dt><b>PROT_SEM</b> (since Linux 2.5.7)</dt> 
<dd>The memory can be used for atomic operations. This flag was introduced as part of the <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) implementation (in order to guarantee the ability to perform atomic operations required by commands such as <b>FUTEX_WAIT</b>), but is not currently used in on any architecture.</dd> 
<dt><b>PROT_SAO</b> (since Linux 2.6.26)</dt> 
<dd>The memory should have strong access ordering. This feature is specific to the PowerPC architecture (version 2.06 of the architecture specification adds the SAO CPU feature, and it is available on POWER 7 or PowerPC A2, for example).</dd>
</dl>
<p>Additionally (since Linux 2.6.0), <i>prot</i> can have one of the following flags set:</p>
<dl> 
<dt><b>PROT_GROWSUP</b></dt> 
<dd>Apply the protection mode up to the end of a mapping that grows upwards. (Such mappings are created for the stack area on architectures—for example, HP-PARISC—that have an upwardly growing stack.)</dd> 
<dt><b>PROT_GROWSDOWN</b></dt> 
<dd>Apply the protection mode down to the beginning of a mapping that grows downward (which should be a stack segment or a segment mapped with the <b>MAP_GROWSDOWN</b> flag set).</dd>
</dl>
<p>Like <b>mprotect</b>(), <b>pkey_mprotect</b>() changes the protection on the pages specified by <i>addr</i> and <i>size</i>. The <i>pkey</i> argument specifies the protection key (see <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7)) to assign to the memory. The protection key must be allocated with <b><a href="/docs/linux/man/2-pkey_alloc/">pkey_alloc</a></b>(2) before it is passed to <b>pkey_mprotect</b>(). For an example of the use of this system call, see <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mprotect</b>() and <b>pkey_mprotect</b>() return zero. On error, these system calls return -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The memory cannot be given the specified access. This can happen, for example, if you <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) a file to which you have read-only access, then ask <b>mprotect</b>() to mark it <b>PROT_WRITE</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is not a valid pointer, or not a multiple of the system page size.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pkey_mprotect</b>()) <i>pkey</i> has not been allocated with <b><a href="/docs/linux/man/2-pkey_alloc/">pkey_alloc</a></b>(2)</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Both <b>PROT_GROWSUP</b> and <b>PROT_GROWSDOWN</b> were specified in <i>prot</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flags specified in <i>prot</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(PowerPC architecture) <b>PROT_SAO</b> was specified in <i>prot</i>, but SAO hardware feature is not available.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Internal kernel structures could not be allocated.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Addresses in the range [<i>addr</i>, <i>addr</i>+<i>size</i>-1] are invalid for the address space of the process, or specify one or more pages that are not mapped. (Before Linux 2.4.19, the error <b>EFAULT</b> was incorrectly produced for these cases.)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Changing the protection of a memory region would result in the total number of mappings with distinct attributes (e.g., read versus read/write protection) exceeding the allowed maximum. (For example, making the protection of a range <b>PROT_READ</b> in the middle of a region currently protected as <b>PROT_READ|PROT_WRITE</b> would result in three mappings: two read/write mappings at each end and a read-only mapping in the middle.)</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX says that the behavior of <b>mprotect</b>() is unspecified if it is applied to a region of memory that was not obtained via <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p>
<p>On Linux, it is always permissible to call <b>mprotect</b>() on any address in a process's address space (except for the kernel vsyscall area). In particular, it can be used to change existing code mappings to be writable.</p>
<p>Whether <b>PROT_EXEC</b> has any effect different from <b>PROT_READ</b> depends on processor architecture, kernel version, and process state. If <b>READ_IMPLIES_EXEC</b> is set in the process's personality flags (see <b><a href="/docs/linux/man/2-personality/">personality</a></b>(2)), specifying <b>PROT_READ</b> will implicitly add <b>PROT_EXEC</b>.</p>
<p>On some hardware architectures (e.g., i386), <b>PROT_WRITE</b> implies <b>PROT_READ</b>.</p>
<p>POSIX.1 says that an implementation may permit access other than that specified in <i>prot</i>, but at a minimum can allow write access only if <b>PROT_WRITE</b> has been set, and must not allow any access if <b>PROT_NONE</b> has been set.</p>
<p>Applications should be careful when mixing use of <b>mprotect</b>() and <b>pkey_mprotect</b>(). On x86, when <b>mprotect</b>() is used with <i>prot</i> set to <b>PROT_EXEC</b> a pkey may be allocated and set on the memory implicitly by the kernel, but only when the pkey was 0 previously.</p>
<p>On systems that do not support protection keys in hardware, <b>pkey_mprotect</b>() may still be used, but <i>pkey</i> must be set to -1. When called this way, the operation of <b>pkey_mprotect</b>() is equivalent to <b>mprotect</b>().</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>mprotect</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>pkey_mprotect</b>()</dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>mprotect</b>()</dt> 
<dd>SVr4, SUSv1, POSIX.1-1996.</dd> 
<dt><b>pkey_mprotect</b>()</dt> 
<dd>Linux 4.9, glibc 2.27.</dd>
</dl>  <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>mprotect</b>(). The program allocates four pages of memory, makes the third of these pages read-only, and then executes a loop that walks upward through the allocated region modifying bytes.</p>
<p>An example of what we might see when running the program is the following:</p>

<pre>$<b> ./a.out</b>
Start of region:        0x804c000
Got SIGSEGV at address: 0x804e000
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;malloc.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;unistd.h&gt;
static char *buffer;
static void
handler(int sig, siginfo_t *si, void *unused)
{
    /* Note: calling printf() from a signal handler is not safe
       (and should not be done in production programs), since
       printf() is not async-signal-safe; see signal-safety(7).
       Nevertheless, we use printf() here as a simple way of
       showing that the handler was called.  */
    printf(&quot;Got SIGSEGV at address: %p\n&quot;, si-&gt;si_addr);
    exit(EXIT_FAILURE);
}
int
main(void)
{
    int               pagesize;
    struct sigaction  sa;
    sa.sa_flags = SA_SIGINFO;
    sigemptyset(&amp;sa.sa_mask);
    sa.sa_sigaction = handler;
    if (sigaction(SIGSEGV, &amp;sa, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigaction&quot;);
    pagesize = sysconf(_SC_PAGE_SIZE);
    if (pagesize == -1)
        err(EXIT_FAILURE, &quot;sysconf&quot;);
    /* Allocate a buffer aligned on a page boundary;
       initial protection is PROT_READ | PROT_WRITE.  */
    buffer = memalign(pagesize, 4 * pagesize);
    if (buffer == NULL)
        err(EXIT_FAILURE, &quot;memalign&quot;);
    printf(&quot;Start of region:        %p\n&quot;, buffer);
    if (mprotect(buffer + pagesize * 2, pagesize,
                 PROT_READ) == -1)
        err(EXIT_FAILURE, &quot;mprotect&quot;);
    for (char *p = buffer ; ; )
        *(p++) = 'a';
    printf(&quot;Loop completed\n&quot;);     /* Should never happen */
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7)</p>

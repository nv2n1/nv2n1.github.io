---
title: "pthread_create(3)"
name: "pthread_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_create/"
description: "pthread_create – create a new thread"
---

<p>pthread_create – create a new thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_create(pthread_t *restrict thread,
                   const pthread_attr_t *_Nullable restrict attr,
                   typeof(void *(void *_Nullable)) *start_routine,
                   void *_Nullable restrict arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_create</b>() function starts a new thread in the calling process. The new thread starts execution by invoking <i>start_routine</i>(); <i>arg</i> is passed as the sole argument of <i>start_routine</i>().</p>
<p>The new thread terminates in one of the following ways:</p>
<dl> 
<dt>•</dt> 
<dd>It calls <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), specifying an exit status value that is available to another thread in the same process that calls <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3).</dd> 
<dt>•</dt> 
<dd>It returns from <i>start_routine</i>(). This is equivalent to calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3) with the value supplied in the <i>return</i> statement.</dd> 
<dt>•</dt> 
<dd>It is canceled (see <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3)).</dd> 
<dt>•</dt> 
<dd>Any of the threads in the process calls <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), or the main thread performs a return from <i>main</i>(). This causes the termination of all threads in the process.</dd>
</dl>
<p>The <i>attr</i> argument points to a <i>pthread_attr_t</i> structure whose contents are used at thread creation time to determine attributes for the new thread; this structure is initialized using <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3) and related functions. If <i>attr</i> is NULL, then the thread is created with default attributes.</p>
<p>Before returning, a successful call to <b>pthread_create</b>() stores the ID of the new thread in the buffer pointed to by <i>thread</i>; this identifier is used to refer to the thread in subsequent calls to other pthreads functions.</p>
<p>The new thread inherits a copy of the creating thread's signal mask (<b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3)). The set of pending signals for the new thread is empty (<b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2)). The new thread does not inherit the creating thread's alternate signal stack (<b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2)).</p>
<p>The new thread inherits the calling thread's floating-point environment (<b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)).</p>
<p>The initial value of the new thread's CPU-time clock is 0 (see <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3)).</p> <h3>Linux-specific details</h3>
<p>The new thread inherits copies of the calling thread's capability sets (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)) and CPU affinity mask (see <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_create</b>() returns 0; on error, it returns an error number, and the contents of <i>*thread</i> are undefined.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Insufficient resources to create another thread.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>A system-imposed limit on the number of threads was encountered. There are a number of limits that may trigger this error: the <b>RLIMIT_NPROC</b> soft resource limit (set via <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)), which limits the number of processes and threads for a real user ID, was reached; the kernel's system-wide limit on the number of processes and threads, <i>/proc/sys/kernel/threads-max</i>, was reached (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)); or the maximum number of PIDs, <i>/proc/sys/kernel/pid_max</i>, was reached (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid settings in <i>attr</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>No permission to set the scheduling policy and parameters specified in <i>attr</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_create ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3) for further information on the thread ID returned in <i>*thread</i> by <b>pthread_create</b>(). Unless real-time scheduling policies are being employed, after a call to <b>pthread_create</b>(), it is indeterminate which thread—the caller or the new thread—will next execute.</p>
<p>A thread may either be <i>joinable</i> or <i>detached</i>. If a thread is joinable, then another thread can call <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3) to wait for the thread to terminate and fetch its exit status. Only when a terminated joinable thread has been joined are the last of its resources released back to the system. When a detached thread terminates, its resources are automatically released back to the system: it is not possible to join with the thread in order to obtain its exit status. Making a thread detached is useful for some types of daemon threads whose exit status the application does not need to care about. By default, a new thread is created in a joinable state, unless <i>attr</i> was set to create the thread in a detached state (using <b><a href="/docs/linux/man/3-pthread_attr_setdetachstate/">pthread_attr_setdetachstate</a></b>(3)).</p>
<p>Under the NPTL threading implementation, if the <b>RLIMIT_STACK</b> soft resource limit <i>at the time the program started</i> has any value other than &quot;unlimited&quot;, then it determines the default stack size of new threads. Using <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3), the stack size attribute can be explicitly set in the <i>attr</i> argument used to create a thread, in order to obtain a stack size other than the default. If the <b>RLIMIT_STACK</b> resource limit is set to &quot;unlimited&quot;, a per-architecture value is used for the stack size: 2 MB on most architectures; 4 MB on POWER and Sparc-64.</p> <h2>BUGS</h2>
<p>In the obsolete LinuxThreads implementation, each of the threads in a process has a different process ID. This is in violation of the POSIX threads specification, and is the source of many other nonconformances to the standard; see <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7).</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>pthread_create</b>(), as well as a number of other functions in the pthreads API.</p>
<p>In the following run, on a system providing the NPTL threading implementation, the stack size defaults to the value given by the &quot;stack size&quot; resource limit:</p>

<pre>$<b> ulimit -s</b>
8192            # The stack size limit is 8 MB (0x800000 bytes)
$<b> ./a.out hola salut servus</b>
Thread 1: top of stack near 0xb7dd03b8; argv_string=hola
Thread 2: top of stack near 0xb75cf3b8; argv_string=salut
Thread 3: top of stack near 0xb6dce3b8; argv_string=servus
Joined with thread 1; returned value was HOLA
Joined with thread 2; returned value was SALUT
Joined with thread 3; returned value was SERVUS
</pre><p>In the next run, the program explicitly sets a stack size of 1 MB (using <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3)) for the created threads:</p>

<pre>$<b> ./a.out -s 0x100000 hola salut servus</b>
Thread 1: top of stack near 0xb7d723b8; argv_string=hola
Thread 2: top of stack near 0xb7c713b8; argv_string=salut
Thread 3: top of stack near 0xb7b703b8; argv_string=servus
Joined with thread 1; returned value was HOLA
Joined with thread 2; returned value was SALUT
Joined with thread 3; returned value was SERVUS
</pre><h3>Program source</h3>

<pre>#include &lt;ctype.h&gt;
#include &lt;err.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
struct thread_info {    /* Used as argument to thread_start() */
    pthread_t thread_id;        /* ID returned by pthread_create() */
    int       thread_num;       /* Application-defined thread # */
    char     *argv_string;      /* From command-line argument */
};
/* Thread start function: display address near top of our stack,
   and return upper-cased copy of argv_string.  */
static void *
thread_start(void *arg)
{
    struct thread_info *tinfo = arg;
    char *uargv;
    printf(&quot;Thread %d: top of stack near %p; argv_string=%s\n&quot;,
           tinfo-&gt;thread_num, (void *) &amp;tinfo, tinfo-&gt;argv_string);
    uargv = strdup(tinfo-&gt;argv_string);
    if (uargv == NULL)
        err(EXIT_FAILURE, &quot;strdup&quot;);
    for (char *p = uargv; *p != '\0'; p++)
        *p = toupper(*p);
    return uargv;
}
int
main(int argc, char *argv[])
{
    int                 s, opt;
    void                *res;
    size_t              num_threads;
    ssize_t             stack_size;
    pthread_attr_t      attr;
    struct thread_info  *tinfo;
    /* The &quot;-s&quot; option specifies a stack size for our threads.  */
    stack_size = -1;
    while ((opt = getopt(argc, argv, &quot;s:&quot;)) != -1) {
        switch (opt) {
        case 's':
            stack_size = strtoul(optarg, NULL, 0);
            break;
        default:
            fprintf(stderr, &quot;Usage: %s [-s stack-size] arg...\n&quot;,
                    argv[0]);
            exit(EXIT_FAILURE);
        }
    }
    num_threads = argc - optind;
    /* Initialize thread creation attributes.  */
    s = pthread_attr_init(&amp;attr);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_init&quot;);
    if (stack_size &gt; 0) {
        s = pthread_attr_setstacksize(&amp;attr, stack_size);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_attr_setstacksize&quot;);
    }
    /* Allocate memory for pthread_create() arguments.  */
    tinfo = calloc(num_threads, sizeof(*tinfo));
    if (tinfo == NULL)
        err(EXIT_FAILURE, &quot;calloc&quot;);
    /* Create one thread for each command-line argument.  */
    for (size_t tnum = 0; tnum &lt; num_threads; tnum++) {
        tinfo[tnum].thread_num = tnum + 1;
        tinfo[tnum].argv_string = argv[optind + tnum];
        /* The pthread_create() call stores the thread ID into
           corresponding element of tinfo[].  */
        s = pthread_create(&amp;tinfo[tnum].thread_id, &amp;attr,
                           &amp;thread_start, &amp;tinfo[tnum]);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    }
    /* Destroy the thread attributes object, since it is no
       longer needed.  */
    s = pthread_attr_destroy(&amp;attr);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_destroy&quot;);
    /* Now join with each thread, and display its returned value.  */
    for (size_t tnum = 0; tnum &lt; num_threads; tnum++) {
        s = pthread_join(tinfo[tnum].thread_id, &amp;res);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_join&quot;);
        printf(&quot;Joined with thread %d; returned value was %s\n&quot;,
               tinfo[tnum].thread_num, (char *) res);
        free(res);      /* Free memory allocated by thread */
    }
    free(tinfo);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_detach/">pthread_detach</a></b>(3), <b><a href="/docs/linux/man/3-pthread_equal/">pthread_equal</a></b>(3), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_getattr_np/">pthread_getattr_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setattr_default_np/">pthread_setattr_default_np</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

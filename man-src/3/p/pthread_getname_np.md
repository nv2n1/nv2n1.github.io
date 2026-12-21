---
title: "pthread_getname_np(3)"
name: "pthread_getname_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_getname_np/"
description: "pthread_setname_np, pthread_getname_np – set/get the name of a thread"
---

<p>pthread_setname_np, pthread_getname_np – set/get the name of a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_setname_np(pthread_t thread, const char *name);
int pthread_getname_np(size_t size;
                       pthread_t thread, char name[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>By default, all the threads created using <b>pthread_create</b>() inherit the program name. The <b>pthread_setname_np</b>() function can be used to set a unique name for a thread, which can be useful for debugging multithreaded applications. The thread name is a meaningful C language string, whose length is restricted to 16 characters, including the terminating null byte ('\0'). The <i>thread</i> argument specifies the thread whose name is to be changed; <i>name</i> specifies the new name.</p>
<p>The <b>pthread_getname_np</b>() function can be used to retrieve the name of the thread. The <i>thread</i> argument specifies the thread whose name is to be retrieved. The buffer <i>name</i> is used to return the thread name; <i>size</i> specifies the number of bytes available in <i>name</i>. The buffer specified by <i>name</i> should be at least 16 characters in length. The returned thread name in the output buffer will be null terminated.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p>The <b>pthread_setname_np</b>() function can fail with the following error:</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The length of the string specified pointed to by <i>name</i> exceeds the allowed limit.</dd>
</dl>
<p>The <b>pthread_getname_np</b>() function can fail with the following error:</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The buffer specified by <i>name</i> and <i>size</i> is too small to hold the thread name.</dd>
</dl>
<p>If either of these functions fails to open <i>/proc/self/task/</i>tid<i>/comm</i>, then the call may fail with one of the errors described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_setname_np (), pthread_getname_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.12.</p> <h2>NOTES</h2>
<p><b>pthread_setname_np</b>() internally writes to the thread-specific <i>comm</i> file under the <i>/proc</i> filesystem: <i>/proc/self/task/</i>tid<i>/comm</i>. <b>pthread_getname_np</b>() retrieves it from the same location.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>pthread_setname_np</b>() and <b>pthread_getname_np</b>().</p>
<p>The following shell session shows a sample run of the program:</p>

<pre>$<b> ./a.out</b>;
Created a thread.  Default name is: a.out
The thread name after setting it is THREADFOO.
<b>^Z</b>                           # Suspend the program
[1]+  Stopped           ./a.out
$ <b>ps H -C a.out -o 'pid tid cmd comm'</b>
  PID   TID CMD                         COMMAND
 5990  5990 ./a.out                     a.out
 5990  5991 ./a.out                     THREADFOO
$ <b>cat /proc/5990/task/5990/comm</b>
a.out
$ <b>cat /proc/5990/task/5991/comm</b>
THREADFOO
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;unistd.h&gt;
#define NAMELEN 16
static void *
threadfunc(void *parm)
{
    sleep(5);          // allow main program to set the thread name
    return NULL;
}
int
main(int argc, char *argv[])
{
    pthread_t thread;
    int rc;
    char thread_name[NAMELEN];
    rc = pthread_create(&amp;thread, NULL, threadfunc, NULL);
    if (rc != 0)
        errc(EXIT_FAILURE, rc, &quot;pthread_create&quot;);
    rc = pthread_getname_np(thread, thread_name, NAMELEN);
    if (rc != 0)
        errc(EXIT_FAILURE, rc, &quot;pthread_getname_np&quot;);
    printf(&quot;Created a thread.  Default name is: %s\n&quot;, thread_name);
    rc = pthread_setname_np(thread, (argc &gt; 1) ? argv[1] : &quot;THREADFOO&quot;);
    if (rc != 0)
        errc(EXIT_FAILURE, rc, &quot;pthread_setname_np&quot;);
    sleep(2);
    rc = pthread_getname_np(thread, thread_name, NAMELEN);
    if (rc != 0)
        errc(EXIT_FAILURE, rc, &quot;pthread_getname_np&quot;);
    printf(&quot;The thread name after setting it is %s.\n&quot;, thread_name);
    rc = pthread_join(thread, NULL);
    if (rc != 0)
        errc(EXIT_FAILURE, rc, &quot;pthread_join&quot;);
    printf(&quot;Done\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

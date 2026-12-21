---
title: "pthread_cleanup_push(3)"
name: "pthread_cleanup_push"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_cleanup_push/"
description: "pthread_cleanup_push, pthread_cleanup_pop – push and pop thread cancelation clean-up handlers"
---

<p>pthread_cleanup_push, pthread_cleanup_pop – push and pop thread cancelation clean-up handlers</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
void pthread_cleanup_push(typeof(void (void *)) *routine, void *arg);
void pthread_cleanup_pop(int execute);</code></pre><h2>DESCRIPTION</h2>
<p>These functions manipulate the calling thread's stack of thread-cancelation clean-up handlers. A clean-up handler is a function that is automatically executed when a thread is canceled (or in various other circumstances described below); it might, for example, unlock a mutex so that it becomes available to other threads in the process.</p>
<p>The <b>pthread_cleanup_push</b>() function pushes <i>routine</i> onto the top of the stack of clean-up handlers. When <i>routine</i> is later invoked, it will be given <i>arg</i> as its argument.</p>
<p>The <b>pthread_cleanup_pop</b>() function removes the routine at the top of the stack of clean-up handlers, and optionally executes it if <i>execute</i> is nonzero.</p>
<p>A cancelation clean-up handler is popped from the stack and executed in the following circumstances:</p>
<dl> 
<dt>•</dt> 
<dd>When a thread is canceled, all of the stacked clean-up handlers are popped and executed in the reverse of the order in which they were pushed onto the stack.</dd> 
<dt>•</dt> 
<dd>When a thread terminates by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), all clean-up handlers are executed as described in the preceding point. (Clean-up handlers are <i>not</i> called if the thread terminates by performing a <i>return</i> from the thread start function.)</dd> 
<dt>•</dt> 
<dd>When a thread calls <b>pthread_cleanup_pop</b>() with a nonzero <i>execute</i> argument, the top-most clean-up handler is popped and executed.</dd>
</dl>
<p>POSIX.1 permits <b>pthread_cleanup_push</b>() and <b>pthread_cleanup_pop</b>() to be implemented as macros that expand to text containing '<b>{</b>' and '<b>}</b>', respectively. For this reason, the caller must ensure that calls to these functions are paired within the same function, and at the same lexical nesting level. (In other words, a clean-up handler is established only during the execution of a specified section of code.)</p>
<p>Calling <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) (<b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3)) produces undefined results if any call has been made to <b>pthread_cleanup_push</b>() or <b>pthread_cleanup_pop</b>() without the matching call of the pair since the jump buffer was filled by <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3) (<b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3)). Likewise, calling <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) (<b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3)) from inside a clean-up handler produces undefined results unless the jump buffer was also filled by <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3) (<b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3)) inside the handler.</p> <h2>RETURN VALUE</h2>
<p>These functions do not return a value.</p> <h2>ERRORS</h2>
<p>There are no errors.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_cleanup_push (), pthread_cleanup_pop ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On glibc, the <b>pthread_cleanup_push</b>() and <b>pthread_cleanup_pop</b>() functions <i>are</i> implemented as macros that expand to text containing '<b>{</b>' and '<b>}</b>', respectively. This means that variables declared within the scope of paired calls to these functions will be visible within only that scope.</p>
<p>POSIX.1 says that the effect of using <i>return</i>, <i>break</i>, <i>continue</i>, or <i>goto</i> to prematurely leave a block bracketed <b>pthread_cleanup_push</b>() and <b>pthread_cleanup_pop</b>() is undefined. Portable applications should avoid doing this.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. glibc 2.0.</p> <h2>EXAMPLES</h2>
<p>The program below provides a simple example of the use of the functions described in this page. The program creates a thread that executes a loop bracketed by <b>pthread_cleanup_push</b>() and <b>pthread_cleanup_pop</b>(). This loop increments a global variable, <i>cnt</i>, once each second. Depending on what command-line arguments are supplied, the main thread sends the other thread a cancelation request, or sets a global variable that causes the other thread to exit its loop and terminate normally (by doing a <i>return</i>).</p>
<p>In the following shell session, the main thread sends a cancelation request to the other thread:</p>

<pre>$<b> ./a.out</b>;
New thread started
cnt = 0
cnt = 1
Canceling thread
Called clean-up handler
Thread was canceled; cnt = 0
</pre><p>From the above, we see that the thread was canceled, and that the cancelation clean-up handler was called and it reset the value of the global variable <i>cnt</i> to 0.</p>
<p>In the next run, the main program sets a global variable that causes other thread to terminate normally:</p>

<pre>$<b> ./a.out x</b>;
New thread started
cnt = 0
cnt = 1
Thread terminated normally; cnt = 2
</pre><p>From the above, we see that the clean-up handler was not executed (because <i>cleanup_pop_arg</i> was 0), and therefore the value of <i>cnt</i> was not reset.</p>
<p>In the next run, the main program sets a global variable that causes the other thread to terminate normally, and supplies a nonzero value for <i>cleanup_pop_arg</i>:</p>

<pre>$<b> ./a.out x 1</b>;
New thread started
cnt = 0
cnt = 1
Called clean-up handler
Thread terminated normally; cnt = 0
</pre><p>In the above, we see that although the thread was not canceled, the clean-up handler was executed, because the argument given to <b>pthread_cleanup_pop</b>() was nonzero.</p> <h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
static int done = 0;
static int cleanup_pop_arg = 0;
static int cnt = 0;
static void
cleanup_handler(void *arg)
{
    printf(&quot;Called clean-up handler\n&quot;);
    cnt = 0;
}
static void *
thread_start(void *arg)
{
    time_t curr;
    printf(&quot;New thread started\n&quot;);
    pthread_cleanup_push(cleanup_handler, NULL);
    curr = time(NULL);
    while (!done) {
        pthread_testcancel();           /* A cancelation point */
        if (curr &lt; time(NULL)) {
            curr = time(NULL);
            printf(&quot;cnt = %d\n&quot;, cnt);  /* A cancelation point */
            cnt++;
        }
    }
    pthread_cleanup_pop(cleanup_pop_arg);
    return NULL;
}
int
main(int argc, char *argv[])
{
    pthread_t thr;
    int s;
    void *res;
    s = pthread_create(&amp;thr, NULL, thread_start, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    sleep(2);           /* Allow new thread to run a while */
    if (argc &gt; 1) {
        if (argc &gt; 2)
            cleanup_pop_arg = atoi(argv[2]);
        done = 1;
    } else {
        printf(&quot;Canceling thread\n&quot;);
        s = pthread_cancel(thr);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;pthread_cancel&quot;);
    }
    s = pthread_join(thr, &amp;res);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_join&quot;);
    if (res == PTHREAD_CANCELED)
        printf(&quot;Thread was canceled; cnt = %d\n&quot;, cnt);
    else
        printf(&quot;Thread terminated normally; cnt = %d\n&quot;, cnt);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cleanup_push_defer_np/">pthread_cleanup_push_defer_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_testcancel/">pthread_testcancel</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>

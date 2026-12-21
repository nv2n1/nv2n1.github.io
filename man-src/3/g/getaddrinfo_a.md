---

title: "getaddrinfo_a(3)"
name: "getaddrinfo_a"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getaddrinfo_a/"
description: "getaddrinfo_a, gai_suspend, gai_error, gai_cancel – asynchronous network address and service translation"
---

<p>getaddrinfo_a, gai_suspend, gai_error, gai_cancel – asynchronous network address and service translation</p> <h2>LIBRARY</h2>
<p>Asynchronous name lookup library (<i>libanl</i>, <i>-lanl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;netdb.h&gt;
int getaddrinfo_a(int mode, struct gaicb *list[restrict n],
                  int n, struct sigevent *restrict sevp);
int gai_suspend(const struct gaicb *const list[n], int n,
                  const struct timespec *timeout);
int gai_error(struct gaicb *req);
int gai_cancel(struct gaicb *req);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getaddrinfo_a</b>() function performs the same task as <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), but allows multiple name look-ups to be performed asynchronously, with optional notification on completion of look-up operations.</p>
<p>The <i>mode</i> argument has one of the following values:</p>
<dl> 
<dt><b>GAI_WAIT</b></dt> 
<dd>Perform the look-ups synchronously. The call blocks until the look-ups have completed.</dd> 
<dt><b>GAI_NOWAIT</b></dt> 
<dd>Perform the look-ups asynchronously. The call returns immediately, and the requests are resolved in the background. See the discussion of the <i>sevp</i> argument below.</dd>
</dl>
<p>The array <i>list</i> specifies the look-up requests to process. The <i>n</i> argument specifies the number of elements in <i>list</i>. The requested look-up operations are started in parallel. NULL elements in <i>list</i> are ignored. Each request is described by a <i>gaicb</i> structure, defined as follows:</p>

<pre>struct gaicb {
    const char            *ar_name;
    const char            *ar_service;
    const struct addrinfo *ar_request;
    struct addrinfo       *ar_result;
};
</pre><p>The elements of this structure correspond to the arguments of <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3). Thus, <i>ar_name</i> corresponds to the <i>node</i> argument and <i>ar_service</i> to the <i>service</i> argument, identifying an Internet host and a service. The <i>ar_request</i> element corresponds to the <i>hints</i> argument, specifying the criteria for selecting the returned socket address structures. Finally, <i>ar_result</i> corresponds to the <i>res</i> argument; you do not need to initialize this element, it will be automatically set when the request is resolved. The <i>addrinfo</i> structure referenced by the last two elements is described in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p>
<p>When <i>mode</i> is specified as <b>GAI_NOWAIT</b>, notifications about resolved requests can be obtained by employing the <i>sigevent</i> structure pointed to by the <i>sevp</i> argument. For the definition and general details of this structure, see <b>sigevent</b>(3type). The <i>sevp-&gt;sigev_notify</i> field can have the following values:</p>
<dl> 
<dt><b>SIGEV_NONE</b></dt> 
<dd>Don't provide any notification.</dd> 
<dt><b>SIGEV_SIGNAL</b></dt> 
<dd>When a look-up completes, generate the signal <i>sigev_signo</i> for the process. See <b>sigevent</b>(3type) for general details. The <i>si_code</i> field of the <i>siginfo_t</i> structure will be set to <b>SI_ASYNCNL</b>.</dd> 
<dt><b>SIGEV_THREAD</b></dt> 
<dd>When a look-up completes, invoke <i>sigev_notify_function</i> as if it were the start function of a new thread. See <b>sigevent</b>(3type) for details.</dd>
</dl>
<p>For <b>SIGEV_SIGNAL</b> and <b>SIGEV_THREAD</b>, it may be useful to point <i>sevp-&gt;sigev_value.sival_ptr</i> to <i>list</i>.</p>
<p>The <b>gai_suspend</b>() function suspends execution of the calling thread, waiting for the completion of one or more requests in the array <i>list</i>. The <i>n</i> argument specifies the size of the array <i>list</i>. The call blocks until one of the following occurs:</p>
<dl> 
<dt>•</dt> 
<dd>One or more of the operations in <i>list</i> completes.</dd> 
<dt>•</dt> 
<dd>The call is interrupted by a signal that is caught.</dd> 
<dt>•</dt> 
<dd>The time interval specified in <i>timeout</i> elapses. This argument specifies a timeout in seconds plus nanoseconds (see <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) for details of the <i>timespec</i> structure). If <i>timeout</i> is NULL, then the call blocks indefinitely (until one of the events above occurs).</dd>
</dl>
<p>No explicit indication of which request was completed is given; you must determine which request(s) have completed by iterating with <b>gai_error</b>() over the list of requests.</p>
<p>The <b>gai_error</b>() function returns the status of the request <i>req</i>: either <b>EAI_INPROGRESS</b> if the request was not completed yet, 0 if it was handled successfully, or an error code if the request could not be resolved.</p>
<p>The <b>gai_cancel</b>() function cancels the request <i>req</i>. If the request has been canceled successfully, the error status of the request will be set to <b>EAI_CANCELED</b> and normal asynchronous notification will be performed. The request cannot be canceled if it is currently being processed; in that case, it will be handled as if <b>gai_cancel</b>() has never been called. If <i>req</i> is NULL, an attempt is made to cancel all outstanding requests that the process has made.</p> <h2>RETURN VALUE</h2>
<p>The <b>getaddrinfo_a</b>() function returns 0 if all of the requests have been enqueued successfully, or one of the following nonzero error codes:</p>
<dl> 
<dt><b>EAI_AGAIN</b></dt> 
<dd>The resources necessary to enqueue the look-up requests were not available. The application may check the error status of each request to determine which ones failed.</dd> 
<dt><b>EAI_MEMORY</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EAI_SYSTEM</b></dt> 
<dd><i>mode</i> is invalid.</dd>
</dl>
<p>The <b>gai_suspend</b>() function returns 0 if at least one of the listed requests has been completed. Otherwise, it returns one of the following nonzero error codes:</p>
<dl> 
<dt><b>EAI_AGAIN</b></dt> 
<dd>The given timeout expired before any of the requests could be completed.</dd> 
<dt><b>EAI_ALLDONE</b></dt> 
<dd>There were no actual requests given to the function.</dd> 
<dt><b>EAI_INTR</b></dt> 
<dd>A signal has interrupted the function. Note that this interruption might have been caused by signal notification of some completed look-up request.</dd>
</dl>
<p>The <b>gai_error</b>() function can return <b>EAI_INPROGRESS</b> for an unfinished look-up request, 0 for a successfully completed look-up (as described above), one of the error codes that could be returned by <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), or the error code <b>EAI_CANCELED</b> if the request has been canceled explicitly before it could be finished.</p>
<p>The <b>gai_cancel</b>() function can return one of these values:</p>
<dl> 
<dt><b>EAI_CANCELED</b></dt> 
<dd>The request has been canceled successfully.</dd> 
<dt><b>EAI_NOTCANCELED</b></dt> 
<dd>The request has not been canceled.</dd> 
<dt><b>EAI_ALLDONE</b></dt> 
<dd>The request has already completed.</dd>
</dl>
<p>The <b><a href="/docs/linux/man/3-gai_strerror/">gai_strerror</a></b>(3) function translates these error codes to a human readable string, suitable for error reporting.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getaddrinfo_a (), gai_suspend (), gai_error (), gai_cancel ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.2.3.</p>
<p>The interface of <b>getaddrinfo_a</b>() was modeled after the <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3) interface.</p> <h2>EXAMPLES</h2>
<p>Two examples are provided: a simple example that resolves several requests in parallel synchronously, and a complex example showing some of the asynchronous capabilities.</p> <h3>Synchronous example</h3>
<p>The program below simply resolves several hostnames in parallel, giving a speed-up compared to resolving the hostnames sequentially using <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3). The program might be used like this:</p>

<pre>$<b> ./a.out mirrors.kernel.org enoent.linuxfoundation.org gnu.org</b>;
mirrors.kernel.org: 139.178.88.99
enoent.linuxfoundation.org: Name or service not known
gnu.org: 209.51.188.116
</pre><p>Here is the program source code</p>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define MALLOC(n, type)  ((type *) reallocarray(NULL, n, sizeof(type)))
int
main(int argc, char *argv[])
{
    int ret;
    struct gaicb *reqs[argc - 1];
    char host[NI_MAXHOST];
    struct addrinfo *res;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s HOST...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    for (size_t i = 0; i &lt; argc - 1; i++) {
        reqs[i] = MALLOC(1, struct gaicb);
        if (reqs[i] == NULL)
            err(EXIT_FAILURE, &quot;malloc&quot;);
        memset(reqs[i], 0, sizeof(*reqs[0]));
        reqs[i]-&gt;ar_name = argv[i + 1];
    }
    ret = getaddrinfo_a(GAI_WAIT, reqs, argc - 1, NULL);
    if (ret != 0) {
        fprintf(stderr, &quot;getaddrinfo_a() failed: %s\n&quot;,
                gai_strerror(ret));
        exit(EXIT_FAILURE);
    }
    for (size_t i = 0; i &lt; argc - 1; i++) {
        printf(&quot;%s: &quot;, reqs[i]-&gt;ar_name);
        ret = gai_error(reqs[i]);
        if (ret == 0) {
            res = reqs[i]-&gt;ar_result;
            ret = getnameinfo(res-&gt;ai_addr, res-&gt;ai_addrlen,
                              host, sizeof(host),
                              NULL, 0, NI_NUMERICHOST);
            if (ret != 0) {
                fprintf(stderr, &quot;getnameinfo() failed: %s\n&quot;,
                        gai_strerror(ret));
                exit(EXIT_FAILURE);
            }
            puts(host);
        } else {
            puts(gai_strerror(ret));
        }
    }
    exit(EXIT_SUCCESS);
}
</pre> <h3>Asynchronous example</h3>
<p>This example shows a simple interactive <b>getaddrinfo_a</b>() front-end. The notification facility is not demonstrated.</p>
<p>An example session might look like this:</p>

<pre>$<b> ./a.out</b>;
&gt; a mirrors.kernel.org enoent.linuxfoundation.org gnu.org
&gt; c 2
[2] gnu.org: Request not canceled
&gt; w 0 1
[00] mirrors.kernel.org: Finished
&gt; l
[00] mirrors.kernel.org: 139.178.88.99
[01] enoent.linuxfoundation.org: Processing request in progress
[02] gnu.org: 209.51.188.116
&gt; l
[00] mirrors.kernel.org: 139.178.88.99
[01] enoent.linuxfoundation.org: Name or service not known
[02] gnu.org: 209.51.188.116
</pre><p>The program source is as follows:</p>

<pre>#define _GNU_SOURCE
#include &lt;assert.h&gt;
#include &lt;err.h&gt;
#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define CALLOC(n, type)  ((type *) calloc(n, sizeof(type)))
#define REALLOCF(ptr, n, type)                                          \
({                                                                      \
    static_assert(__builtin_types_compatible_p(typeof(ptr), type *));   \
                                                                        \
    (type *) reallocarrayf(ptr, n, sizeof(type));                       \
})
static struct gaicb **reqs = NULL;
static size_t nreqs = 0;
static inline void *
reallocarrayf(void *p, size_t n, size_t size)
{
    void  *q;
    q = reallocarray(p, n, size);
    if (q == NULL &amp;&amp; n != 0 &amp;&amp; size != 0)
        free(p);
    return q;
}
static char *
getcmd(void)
{
    static char buf[256];
    fputs(&quot;&gt; &quot;, stdout);
    fflush(stdout);
    if (fgets(buf, sizeof(buf), stdin) == NULL)
        return NULL;
    if (buf[strlen(buf) - 1] == '\n')
        buf[strlen(buf) - 1] = 0;
    return buf;
}
/* Add requests for specified hostnames.  */
static void
add_requests(void)
{
    size_t nreqs_base = nreqs;
    char *host;
    int ret;
    while ((host = strtok(NULL, &quot; &quot;))) {
        nreqs++;
        reqs = REALLOCF(reqs, nreqs, struct gaicb *);
        if (reqs == NULL)
            err(EXIT_FAILURE, &quot;reallocf&quot;);
        reqs[nreqs - 1] = CALLOC(1, struct gaicb);
        if (reqs[nreqs - 1] == NULL)
            err(EXIT_FAILURE, &quot;calloc&quot;);
        reqs[nreqs - 1]-&gt;ar_name = strdup(host);
    }
    /* Queue nreqs_base..nreqs requests.  */
    ret = getaddrinfo_a(GAI_NOWAIT, &amp;reqs[nreqs_base],
                        nreqs - nreqs_base, NULL);
    if (ret) {
        fprintf(stderr, &quot;getaddrinfo_a() failed: %s\n&quot;,
                gai_strerror(ret));
        exit(EXIT_FAILURE);
    }
}
/* Wait until at least one of specified requests completes.  */
static void
wait_requests(void)
{
    char *id;
    int ret;
    size_t n;
    struct gaicb const **wait_reqs;
    wait_reqs = CALLOC(nreqs, const struct gaicb *);
    if (wait_reqs == NULL)
        err(EXIT_FAILURE, &quot;calloc&quot;);
                /* NULL elements are ignored by gai_suspend().  */
    while ((id = strtok(NULL, &quot; &quot;)) != NULL) {
        n = atoi(id);
        if (n &gt;= nreqs) {
            printf(&quot;Bad request number: %s\n&quot;, id);
            return;
        }
        wait_reqs[n] = reqs[n];
    }
    ret = gai_suspend(wait_reqs, nreqs, NULL);
    if (ret) {
        printf(&quot;gai_suspend(): %s\n&quot;, gai_strerror(ret));
        return;
    }
    for (size_t i = 0; i &lt; nreqs; i++) {
        if (wait_reqs[i] == NULL)
            continue;
        ret = gai_error(reqs[i]);
        if (ret == EAI_INPROGRESS)
            continue;
        printf(&quot;[%02zu] %s: %s\n&quot;, i, reqs[i]-&gt;ar_name,
               ret == 0 ? &quot;Finished&quot; : gai_strerror(ret));
    }
}
/* Cancel specified requests.  */
static void
cancel_requests(void)
{
    char *id;
    int ret;
    size_t n;
    while ((id = strtok(NULL, &quot; &quot;)) != NULL) {
        n = atoi(id);
        if (n &gt;= nreqs) {
            printf(&quot;Bad request number: %s\n&quot;, id);
            return;
        }
        ret = gai_cancel(reqs[n]);
        printf(&quot;[%s] %s: %s\n&quot;, id, reqs[atoi(id)]-&gt;ar_name,
               gai_strerror(ret));
    }
}
/* List all requests.  */
static void
list_requests(void)
{
    int ret;
    char host[NI_MAXHOST];
    struct addrinfo *res;
    for (size_t i = 0; i &lt; nreqs; i++) {
        printf(&quot;[%02zu] %s: &quot;, i, reqs[i]-&gt;ar_name);
        ret = gai_error(reqs[i]);
        if (!ret) {
            res = reqs[i]-&gt;ar_result;
            ret = getnameinfo(res-&gt;ai_addr, res-&gt;ai_addrlen,
                              host, sizeof(host),
                              NULL, 0, NI_NUMERICHOST);
            if (ret) {
                fprintf(stderr, &quot;getnameinfo() failed: %s\n&quot;,
                        gai_strerror(ret));
                exit(EXIT_FAILURE);
            }
            puts(host);
        } else {
            puts(gai_strerror(ret));
        }
    }
}
int
main(void)
{
    char *cmdline;
    char *cmd;
    while ((cmdline = getcmd()) != NULL) {
        cmd = strtok(cmdline, &quot; &quot;);
        if (cmd == NULL) {
            list_requests();
        } else {
            switch (cmd[0]) {
            case 'a':
                add_requests();
                break;
            case 'w':
                wait_requests();
                break;
            case 'c':
                cancel_requests();
                break;
            case 'l':
                list_requests();
                break;
            default:
                fprintf(stderr, &quot;Bad command: %c\n&quot;, cmd[0]);
                break;
            }
        }
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-inet/">inet</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b>sigevent</b>(3type)</p>

---
title: "aio(7)"
name: "aio"
section: "7"
letter: "a"
url: "/docs/linux/man/7-aio/"
description: "aio – POSIX asynchronous I/O overview"
---

<p>aio – POSIX asynchronous I/O overview</p> <h2>DESCRIPTION</h2>
<p>The POSIX asynchronous I/O (AIO) interface allows applications to initiate one or more I/O operations that are performed asynchronously (i.e., in the background). The application can elect to be notified of completion of the I/O operation in a variety of ways: by delivery of a signal, by instantiation of a thread, or no notification at all.</p>
<p>The POSIX AIO interface consists of the following functions:</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3)</dt> 
<dd>Enqueue a read request. This is the asynchronous analog of <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</dd> 
<dt><b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3)</dt> 
<dd>Enqueue a write request. This is the asynchronous analog of <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</dd> 
<dt><b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3)</dt> 
<dd>Enqueue a sync request for the I/O operations on a file descriptor. This is the asynchronous analog of <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) and <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2).</dd> 
<dt><b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3)</dt> 
<dd>Obtain the error status of an enqueued I/O request.</dd> 
<dt><b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3)</dt> 
<dd>Obtain the return status of a completed I/O request.</dd> 
<dt><b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3)</dt> 
<dd>Suspend the caller until one or more of a specified set of I/O requests completes.</dd> 
<dt><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3)</dt> 
<dd>Attempt to cancel outstanding I/O requests on a specified file descriptor.</dd> 
<dt><b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3)</dt> 
<dd>Enqueue multiple I/O requests using a single function call.</dd>
</dl>
<p>The <i>aiocb</i> (&quot;asynchronous I/O control block&quot;) structure defines parameters that control an I/O operation. An argument of this type is employed with all of the functions listed above. This structure has the following form:</p>

<pre>#include &lt;aiocb.h&gt;
struct aiocb {
    /* The order of these fields is implementation-dependent */
    int             aio_fildes;     /* File descriptor */
    off_t           aio_offset;     /* File offset */
    volatile void  *aio_buf;        /* Location of buffer */
    size_t          aio_nbytes;     /* Length of transfer */
    int             aio_reqprio;    /* Request priority */
    struct sigevent aio_sigevent;   /* Notification method */
    int             aio_lio_opcode; /* Operation to be performed;
                                       lio_listio() only */
    /* Various implementation-internal fields not shown */
};
/* Operation codes for 'aio_lio_opcode': */
enum { LIO_READ, LIO_WRITE, LIO_NOP };
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>aio_fildes</i></dt> 
<dd>The file descriptor on which the I/O operation is to be performed.</dd> 
<dt><i>aio_offset</i></dt> 
<dd>This is the file offset at which the I/O operation is to be performed.</dd> 
<dt><i>aio_buf</i></dt> 
<dd>This is the buffer used to transfer data for a read or write operation.</dd> 
<dt><i>aio_nbytes</i></dt> 
<dd>This is the size of the buffer pointed to by <i>aio_buf</i>.</dd> 
<dt><i>aio_reqprio</i></dt> 
<dd>This field specifies a value that is subtracted from the calling thread's real-time priority in order to determine the priority for execution of this I/O request (see <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3)). The specified value must be between 0 and the value returned by <i>sysconf(_SC_AIO_PRIO_DELTA_MAX)</i>. This field is ignored for file synchronization operations.</dd> 
<dt><i>aio_sigevent</i></dt> 
<dd>This field is a structure that specifies how the caller is to be notified when the asynchronous I/O operation completes. Possible values for <i>aio_sigevent.sigev_notify</i> are <b>SIGEV_NONE</b>, <b>SIGEV_SIGNAL</b>, and <b>SIGEV_THREAD</b>. See <b>sigevent</b>(3type) for further details.</dd> 
<dt><i>aio_lio_opcode</i></dt> 
<dd>The type of operation to be performed; used only for <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3).</dd>
</dl>
<p>In addition to the standard functions listed above, the GNU C library provides the following extension to the POSIX AIO API:</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-aio_init/">aio_init</a></b>(3)</dt> 
<dd>Set parameters for tuning the behavior of the glibc POSIX AIO implementation.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>aio_reqprio</i> field of the <i>aiocb</i> structure was less than 0, or was greater than the limit returned by the call <i>sysconf(_SC_AIO_PRIO_DELTA_MAX)</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. glibc 2.1.</p> <h2>NOTES</h2>
<p>It is a good idea to zero out the control block buffer before use (see <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3)). The control block buffer and the buffer pointed to by <i>aio_buf</i> must not be changed while the I/O operation is in progress. These buffers must remain valid until the I/O operation completes.</p>
<p>Simultaneous asynchronous read or write operations using the same <i>aiocb</i> structure yield undefined results.</p>
<p>The current Linux POSIX AIO implementation is provided in user space by glibc. This has a number of limitations, most notably that maintaining multiple threads to perform I/O operations is expensive and scales poorly. Work has been in progress for some time on a kernel state-machine-based implementation of asynchronous I/O (see <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2)), but this implementation hasn't yet matured to the point where the POSIX AIO implementation can be completely reimplemented using the kernel system calls.</p> <h2>EXAMPLES</h2>
<p>The program below opens each of the files named in its command-line arguments and queues a request on the resulting file descriptor using <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3). The program then loops, periodically monitoring each of the I/O operations that is still in progress using <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3). Each of the I/O requests is set up to provide notification by delivery of a signal. After all I/O requests have completed, the program retrieves their status using <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3).</p>
<p>The <b>SIGQUIT</b> signal (generated by typing control-\) causes the program to request cancelation of each of the outstanding requests using <b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3).</p>
<p>Here is an example of what we might see when running this program. In this example, the program queues two requests to standard input, and these are satisfied by two lines of input containing &quot;abc&quot; and &quot;x&quot;.</p>

<pre>$<b> ./a.out /dev/stdin /dev/stdin</b>;
opened /dev/stdin on descriptor 3
opened /dev/stdin on descriptor 4
aio_error():
    for request 0 (descriptor 3): In progress
    for request 1 (descriptor 4): In progress
<b>abc</b>
I/O completion signal received
aio_error():
    for request 0 (descriptor 3): I/O succeeded
    for request 1 (descriptor 4): In progress
aio_error():
    for request 1 (descriptor 4): In progress
<b>x</b>
I/O completion signal received
aio_error():
    for request 1 (descriptor 4): I/O succeeded
All I/O requests completed
aio_return():
    for request 0 (descriptor 3): 4
    for request 1 (descriptor 4): 2
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;errno.h&gt;
#include &lt;aio.h&gt;
#include &lt;signal.h&gt;
#define BUF_SIZE 20     /* Size of buffers for read operations */
struct ioRequest {      /* Application-defined structure for tracking
                           I/O requests */
    int           reqNum;
    int           status;
    struct aiocb *aiocbp;
};
static volatile sig_atomic_t gotSIGQUIT = 0;
                        /* On delivery of SIGQUIT, we attempt to
                           cancel all outstanding I/O requests */
static void             /* Handler for SIGQUIT */
quitHandler(int sig)
{
    gotSIGQUIT = 1;
}
#define IO_SIGNAL SIGUSR1   /* Signal used to notify I/O completion */
static void                 /* Handler for I/O completion signal */
aioSigHandler(int sig, siginfo_t *si, void *ucontext)
{
    if (si-&gt;si_code == SI_ASYNCIO) {
        write(STDOUT_FILENO, &quot;I/O completion signal received\n&quot;, 31);
        /* The corresponding ioRequest structure would be available as
               struct ioRequest *ioReq = si-&gt;si_value.sival_ptr;
           and the file descriptor would then be available via
               ioReq-&gt;aiocbp-&gt;aio_fildes */
    }
}
int
main(int argc, char *argv[])
{
    struct sigaction sa;
    int s;
    int numReqs;        /* Total number of queued I/O requests */
    int openReqs;       /* Number of I/O requests still in progress */
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s &lt;pathname&gt; &lt;pathname&gt;...\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    numReqs = argc - 1;
    /* Allocate our arrays.  */
    struct ioRequest *ioList = calloc(numReqs, sizeof(*ioList));
    if (ioList == NULL)
        err(EXIT_FAILURE, &quot;calloc&quot;);
    struct aiocb *aiocbList = calloc(numReqs, sizeof(*aiocbList));
    if (aiocbList == NULL)
        err(EXIT_FAILURE, &quot;calloc&quot;);
    /* Establish handlers for SIGQUIT and the I/O completion signal.  */
    sa.sa_flags = SA_RESTART;
    sigemptyset(&amp;sa.sa_mask);
    sa.sa_handler = quitHandler;
    if (sigaction(SIGQUIT, &amp;sa, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigaction&quot;);
    sa.sa_flags = SA_RESTART | SA_SIGINFO;
    sa.sa_sigaction = aioSigHandler;
    if (sigaction(IO_SIGNAL, &amp;sa, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigaction&quot;);
    /* Open each file specified on the command line, and queue
       a read request on the resulting file descriptor.  */
    for (size_t j = 0; j &lt; numReqs; j++) {
        ioList[j].reqNum = j;
        ioList[j].status = EINPROGRESS;
        ioList[j].aiocbp = &amp;aiocbList[j];
        ioList[j].aiocbp-&gt;aio_fildes = open(argv[j + 1], O_RDONLY);
        if (ioList[j].aiocbp-&gt;aio_fildes == -1)
            err(EXIT_FAILURE, &quot;open&quot;);
        printf(&quot;opened %s on descriptor %d\n&quot;, argv[j + 1],
                ioList[j].aiocbp-&gt;aio_fildes);
        ioList[j].aiocbp-&gt;aio_buf = malloc(BUF_SIZE);
        if (ioList[j].aiocbp-&gt;aio_buf == NULL)
            err(EXIT_FAILURE, &quot;malloc&quot;);
        ioList[j].aiocbp-&gt;aio_nbytes = BUF_SIZE;
        ioList[j].aiocbp-&gt;aio_reqprio = 0;
        ioList[j].aiocbp-&gt;aio_offset = 0;
        ioList[j].aiocbp-&gt;aio_sigevent.sigev_notify = SIGEV_SIGNAL;
        ioList[j].aiocbp-&gt;aio_sigevent.sigev_signo = IO_SIGNAL;
        ioList[j].aiocbp-&gt;aio_sigevent.sigev_value.sival_ptr =
                                &amp;ioList[j];
        s = aio_read(ioList[j].aiocbp);
        if (s == -1)
            err(EXIT_FAILURE, &quot;aio_read&quot;);
    }
    openReqs = numReqs;
    /* Loop, monitoring status of I/O requests.  */
    while (openReqs &gt; 0) {
        sleep(3);       /* Delay between each monitoring step */
        if (gotSIGQUIT) {
            /* On receipt of SIGQUIT, attempt to cancel each of the
               outstanding I/O requests, and display status returned
               from the cancelation requests.  */
            printf(&quot;got SIGQUIT; canceling I/O requests: \n&quot;);
            for (size_t j = 0; j &lt; numReqs; j++) {
                if (ioList[j].status == EINPROGRESS) {
                    printf(&quot;    Request %zu on descriptor %d:&quot;, j,
                            ioList[j].aiocbp-&gt;aio_fildes);
                    s = aio_cancel(ioList[j].aiocbp-&gt;aio_fildes,
                            ioList[j].aiocbp);
                    if (s == AIO_CANCELED)
                        printf(&quot;I/O canceled\n&quot;);
                    else if (s == AIO_NOTCANCELED)
                        printf(&quot;I/O not canceled\n&quot;);
                    else if (s == AIO_ALLDONE)
                        printf(&quot;I/O all done\n&quot;);
                    else
                        perror(&quot;aio_cancel&quot;);
                }
            }
            gotSIGQUIT = 0;
        }
        /* Check the status of each I/O request that is still
           in progress.  */
        printf(&quot;aio_error():\n&quot;);
        for (size_t j = 0; j &lt; numReqs; j++) {
            if (ioList[j].status == EINPROGRESS) {
                printf(&quot;    for request %zu (descriptor %d): &quot;,
                        j, ioList[j].aiocbp-&gt;aio_fildes);
                ioList[j].status = aio_error(ioList[j].aiocbp);
                switch (ioList[j].status) {
                case 0:
                    printf(&quot;I/O succeeded\n&quot;);
                    break;
                case EINPROGRESS:
                    printf(&quot;In progress\n&quot;);
                    break;
                case ECANCELED:
                    printf(&quot;Canceled\n&quot;);
                    break;
                default:
                    perror(&quot;aio_error&quot;);
                    break;
                }
                if (ioList[j].status != EINPROGRESS)
                    openReqs--;
            }
        }
    }
    printf(&quot;All I/O requests completed\n&quot;);
    /* Check status return of all I/O requests.  */
    printf(&quot;aio_return():\n&quot;);
    for (size_t j = 0; j &lt; numReqs; j++) {
        ssize_t s;
        s = aio_return(ioList[j].aiocbp);
        printf(&quot;    for request %zu (descriptor %d): %zd\n&quot;,
                j, ioList[j].aiocbp-&gt;aio_fildes, s);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_init/">aio_init</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3)</p>
<p>&quot;Asynchronous I/O Support in Linux 2.5&quot;, Bhattacharya, Pratt, Pulavarty, and Morgan, Proceedings of the Linux Symposium, 2003, <a href="https://www.kernel.org/doc/ols/2003/ols2003-pages-351-366.pdf">https://www.kernel.org/doc/ols/2003/ols2003-pages-351-366.pdf</a></p>

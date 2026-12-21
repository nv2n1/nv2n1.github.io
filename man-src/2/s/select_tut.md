---

title: "select_tut(2)"
name: "select_tut"
section: "2"
letter: "s"
url: "/docs/linux/man/2-select_tut/"
description: "select, pselect – synchronous I/O multiplexing"
---

<p>select, pselect – synchronous I/O multiplexing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>See select(2)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>select</b>() and <b>pselect</b>() system calls are used to efficiently monitor multiple file descriptors, to see if any of them is, or becomes, &quot;ready&quot;; that is, to see whether I/O becomes possible, or an &quot;exceptional condition&quot; has occurred on any of the file descriptors.</p>
<p>This page provides background and tutorial information on the use of these system calls. For details of the arguments and semantics of <b>select</b>() and <b>pselect</b>(), see <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</p> <h3>Combining signal and data events</h3>
<p><b>pselect</b>() is useful if you are waiting for a signal as well as for file descriptor(s) to become ready for I/O. Programs that receive signals normally use the signal handler only to raise a global flag. The global flag will indicate that the event must be processed in the main loop of the program. A signal will cause the <b>select</b>() (or <b>pselect</b>()) call to return with <i>errno</i> set to <b>EINTR</b>. This behavior is essential so that signals can be processed in the main loop of the program, otherwise <b>select</b>() would block indefinitely.</p>
<p>Now, somewhere in the main loop will be a conditional to check the global flag. So we must ask: what if a signal arrives after the conditional, but before the <b>select</b>() call? The answer is that <b>select</b>() would block indefinitely, even though an event is actually pending. This race condition is solved by the <b>pselect</b>() call. This call can be used to set the signal mask to a set of signals that are to be received only within the <b>pselect</b>() call. For instance, let us say that the event in question was the exit of a child process. Before the start of the main loop, we would block <b>SIGCHLD</b> using <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2). Our <b>pselect</b>() call would enable <b>SIGCHLD</b> by using an empty signal mask. Our program would look like:</p>

<pre>static volatile sig_atomic_t got_SIGCHLD = 0;
static void
child_sig_handler(int sig)
{
    got_SIGCHLD = 1;
}
int
main(int argc, char *argv[])
{
    sigset_t sigmask, empty_mask;
    struct sigaction sa;
    fd_set readfds, writefds, exceptfds;
    int r;
    sigemptyset(&amp;sigmask);
    sigaddset(&amp;sigmask, SIGCHLD);
    if (sigprocmask(SIG_BLOCK, &amp;sigmask, NULL) == -1) {
        perror(&quot;sigprocmask&quot;);
        exit(EXIT_FAILURE);
    }
    sa.sa_flags = 0;
    sa.sa_handler = child_sig_handler;
    sigemptyset(&amp;sa.sa_mask);
    if (sigaction(SIGCHLD, &amp;sa, NULL) == -1) {
        perror(&quot;sigaction&quot;);
        exit(EXIT_FAILURE);
    }
    sigemptyset(&amp;empty_mask);
    for (;;) {          /* main loop */
        /* Initialize readfds, writefds, and exceptfds
           before the pselect() call.  (Code omitted.)  */
        r = pselect(nfds, &amp;readfds, &amp;writefds, &amp;exceptfds,
                    NULL, &amp;empty_mask);
        if (r == -1 &amp;&amp; errno != EINTR) {
            /* Handle error */
        }
        if (got_SIGCHLD) {
            got_SIGCHLD = 0;
            /* Handle signalled event here; e.g., wait() for all
               terminated children.  (Code omitted.)  */
        }
        /* main body of program */
    }
}
</pre> <h3>Practical</h3>
<p>So what is the point of <b>select</b>()? Can't I just read and write to my file descriptors whenever I want? The point of <b>select</b>() is that it watches multiple descriptors at the same time and properly puts the process to sleep if there is no activity. UNIX programmers often find themselves in a position where they have to handle I/O from more than one file descriptor where the data flow may be intermittent. If you were to merely create a sequence of <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) calls, you would find that one of your calls may block waiting for data from/to a file descriptor, while another file descriptor is unused though ready for I/O. <b>select</b>() efficiently copes with this situation.</p> <h3>Select law</h3>
<p>Many people who try to use <b>select</b>() come across behavior that is difficult to understand and produces nonportable or borderline results. For instance, the above program is carefully written not to block at any point, even though it does not set its file descriptors to nonblocking mode. It is easy to introduce subtle errors that will remove the advantage of using <b>select</b>(), so here is a list of essentials to watch for when using <b>select</b>().</p>
<dl> 
<dt>1.</dt> 
<dd>You should always try to use <b>select</b>() without a timeout. Your program should have nothing to do if there is no data available. Code that depends on timeouts is not usually portable and is difficult to debug.</dd> 
<dt>2.</dt> 
<dd>The value <i>nfds</i> must be properly calculated for efficiency as explained above.</dd> 
<dt>3.</dt> 
<dd>No file descriptor must be added to any set if you do not intend to check its result after the <b>select</b>() call, and respond appropriately. See next rule.</dd> 
<dt>4.</dt> 
<dd>After <b>select</b>() returns, all file descriptors in all sets should be checked to see if they are ready.</dd> 
<dt>5.</dt> 
<dd>The functions <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), and <b><a href="/docs/linux/man/2-send/">send</a></b>(2) do <i>not</i> necessarily read/write the full amount of data that you have requested. If they do read/write the full amount, it's because you have a low traffic load and a fast stream. This is not always going to be the case. You should cope with the case of your functions managing to send or receive only a single byte.</dd> 
<dt>6.</dt> 
<dd>Never read/write only in single bytes at a time unless you are really sure that you have a small amount of data to process. It is extremely inefficient not to read/write as much data as you can buffer each time. The buffers in the example below are 1024 bytes although they could easily be made larger.</dd> 
<dt>7.</dt> 
<dd>Calls to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), and <b>select</b>() can fail with the error <b>EINTR</b>, and calls to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), and <b><a href="/docs/linux/man/2-send/">send</a></b>(2) can fail with <i>errno</i> set to <b>EAGAIN</b> (<b>EWOULDBLOCK</b>). These results must be properly managed (not done properly above). If your program is not going to receive any signals, then it is unlikely you will get <b>EINTR</b>. If your program does not set nonblocking I/O, you will not get <b>EAGAIN</b>.</dd> 
<dt>8.</dt> 
<dd>Never call <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), or <b><a href="/docs/linux/man/2-send/">send</a></b>(2) with a buffer length of zero.</dd> 
<dt>9.</dt> 
<dd>If the functions <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), and <b><a href="/docs/linux/man/2-send/">send</a></b>(2) fail with errors other than those listed in <b>7.</b>, or one of the input functions returns 0, indicating end of file, then you should <i>not</i> pass that file descriptor to <b>select</b>() again. In the example below, I close the file descriptor immediately, and then set it to -1 to prevent it being included in a set.</dd> 
<dt>10.</dt> 
<dd>The timeout value must be initialized with each new call to <b>select</b>(), since some operating systems modify the structure. <b>pselect</b>() however does not modify its timeout structure.</dd> 
<dt>11.</dt> 
<dd>Since <b>select</b>() modifies its file descriptor sets, if the call is being used in a loop, then the sets must be reinitialized before each call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</p> <h2>NOTES</h2>
<p>Generally speaking, all operating systems that support sockets also support <b>select</b>(). <b>select</b>() can be used to solve many problems in a portable and efficient way that naive programmers try to solve in a more complicated manner using threads, forking, IPCs, signals, memory sharing, and so on.</p>
<p>The <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) system call has the same functionality as <b>select</b>(), and is somewhat more efficient when monitoring sparse file descriptor sets. It is nowadays widely available, but historically was less portable than <b>select</b>().</p>
<p>The Linux-specific <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) API provides an interface that is more efficient than <b><a href="/docs/linux/man/2-select/">select</a></b>(2) and <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) when monitoring large numbers of file descriptors.</p> <h2>EXAMPLES</h2>
<p>Here is an example that better demonstrates the true utility of <b>select</b>(). The listing below is a TCP forwarding program that forwards from one TCP port to another.</p>

<pre>#include &lt;arpa/inet.h&gt;
#include &lt;errno.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/select.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
static int forward_port;
#undef max
#define max(x, y) ((x) &gt; (y) ? (x) : (y))
static int
listen_socket(int listen_port)
{
    int                 lfd;
    int                 yes;
    struct sockaddr_in  addr;
    lfd = socket(AF_INET, SOCK_STREAM, 0);
    if (lfd == -1) {
        perror(&quot;socket&quot;);
        return -1;
    }
    yes = 1;
    if (setsockopt(lfd, SOL_SOCKET, SO_REUSEADDR,
                   &amp;yes, sizeof(yes)) == -1)
    {
        perror(&quot;setsockopt&quot;);
        close(lfd);
        return -1;
    }
    memset(&amp;addr, 0, sizeof(addr));
    addr.sin_port = htons(listen_port);
    addr.sin_family = AF_INET;
    if (bind(lfd, (struct sockaddr *) &amp;addr, sizeof(addr)) == -1) {
        perror(&quot;bind&quot;);
        close(lfd);
        return -1;
    }
    printf(&quot;accepting connections on port %d\n&quot;, listen_port);
    listen(lfd, 10);
    return lfd;
}
static int
connect_socket(int connect_port, char *address)
{
    int                 cfd;
    struct sockaddr_in  addr;
    cfd = socket(AF_INET, SOCK_STREAM, 0);
    if (cfd == -1) {
        perror(&quot;socket&quot;);
        return -1;
    }
    memset(&amp;addr, 0, sizeof(addr));
    addr.sin_port = htons(connect_port);
    addr.sin_family = AF_INET;
    if (!inet_aton(address, (struct in_addr *) &amp;addr.sin_addr.s_addr)) {
        fprintf(stderr, &quot;inet_aton(): bad IP address format\n&quot;);
        close(cfd);
        return -1;
    }
    if (connect(cfd, (struct sockaddr *) &amp;addr, sizeof(addr)) == -1) {
        perror(&quot;connect()&quot;);
        shutdown(cfd, SHUT_RDWR);
        close(cfd);
        return -1;
    }
    return cfd;
}
#define SHUT_FD1 do {                                \
                     if (fd1 &gt;= 0) {                 \
                         shutdown(fd1, SHUT_RDWR);   \
                         close(fd1);                 \
                         fd1 = -1;                   \
                     }                               \
                 } while (0)
#define SHUT_FD2 do {                                \
                     if (fd2 &gt;= 0) {                 \
                         shutdown(fd2, SHUT_RDWR);   \
                         close(fd2);                 \
                         fd2 = -1;                   \
                     }                               \
                 } while (0)
#define BUF_SIZE 1024
int
main(int argc, char *argv[])
{
    int      h;
    int      ready, nfds;
    int      fd1 = -1, fd2 = -1;
    int      buf1_avail = 0, buf1_written = 0;
    int      buf2_avail = 0, buf2_written = 0;
    char     buf1[BUF_SIZE], buf2[BUF_SIZE];
    fd_set   readfds, writefds, exceptfds;
    ssize_t  nbytes;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage\n\tfwd &lt;listen-port&gt; &quot;
                &quot;&lt;forward-to-port&gt; &lt;forward-to-ip-address&gt;\n&quot;);
        exit(EXIT_FAILURE);
    }
    signal(SIGPIPE, SIG_IGN);
    forward_port = atoi(argv[2]);
    h = listen_socket(atoi(argv[1]));
    if (h == -1)
        exit(EXIT_FAILURE);
    for (;;) {
        nfds = 0;
        FD_ZERO(&amp;readfds);
        FD_ZERO(&amp;writefds);
        FD_ZERO(&amp;exceptfds);
        FD_SET(h, &amp;readfds);
        nfds = max(nfds, h);
        if (fd1 &gt; 0 &amp;&amp; buf1_avail &lt; BUF_SIZE)
            FD_SET(fd1, &amp;readfds);
            /* Note: nfds is updated below, when fd1 is added to
               exceptfds.  */
        if (fd2 &gt; 0 &amp;&amp; buf2_avail &lt; BUF_SIZE)
            FD_SET(fd2, &amp;readfds);
        if (fd1 &gt; 0 &amp;&amp; buf2_avail - buf2_written &gt; 0)
            FD_SET(fd1, &amp;writefds);
        if (fd2 &gt; 0 &amp;&amp; buf1_avail - buf1_written &gt; 0)
            FD_SET(fd2, &amp;writefds);
        if (fd1 &gt; 0) {
            FD_SET(fd1, &amp;exceptfds);
            nfds = max(nfds, fd1);
        }
        if (fd2 &gt; 0) {
            FD_SET(fd2, &amp;exceptfds);
            nfds = max(nfds, fd2);
        }
        ready = select(nfds + 1, &amp;readfds, &amp;writefds, &amp;exceptfds, NULL);
        if (ready == -1 &amp;&amp; errno == EINTR)
            continue;
        if (ready == -1) {
            perror(&quot;select()&quot;);
            exit(EXIT_FAILURE);
        }
        if (FD_ISSET(h, &amp;readfds)) {
            socklen_t addrlen;
            struct sockaddr_in client_addr;
            int fd;
            addrlen = sizeof(client_addr);
            memset(&amp;client_addr, 0, addrlen);
            fd = accept(h, (struct sockaddr *) &amp;client_addr, &amp;addrlen);
            if (fd == -1) {
                perror(&quot;accept()&quot;);
            } else {
                SHUT_FD1;
                SHUT_FD2;
                buf1_avail = buf1_written = 0;
                buf2_avail = buf2_written = 0;
                fd1 = fd;
                fd2 = connect_socket(forward_port, argv[3]);
                if (fd2 == -1)
                    SHUT_FD1;
                else
                    printf(&quot;connect from %s\n&quot;,
                           inet_ntoa(client_addr.sin_addr));
                /* Skip any events on the old, closed file
                   descriptors.  */
                continue;
            }
        }
        /* NB: read OOB data before normal reads.  */
        if (fd1 &gt; 0 &amp;&amp; FD_ISSET(fd1, &amp;exceptfds)) {
            char c;
            nbytes = recv(fd1, &amp;c, 1, MSG_OOB);
            if (nbytes &lt; 1)
                SHUT_FD1;
            else
                send(fd2, &amp;c, 1, MSG_OOB);
        }
        if (fd2 &gt; 0 &amp;&amp; FD_ISSET(fd2, &amp;exceptfds)) {
            char c;
            nbytes = recv(fd2, &amp;c, 1, MSG_OOB);
            if (nbytes &lt; 1)
                SHUT_FD2;
            else
                send(fd1, &amp;c, 1, MSG_OOB);
        }
        if (fd1 &gt; 0 &amp;&amp; FD_ISSET(fd1, &amp;readfds)) {
            nbytes = read(fd1, buf1 + buf1_avail,
                          BUF_SIZE - buf1_avail);
            if (nbytes &lt; 1)
                SHUT_FD1;
            else
                buf1_avail += nbytes;
        }
        if (fd2 &gt; 0 &amp;&amp; FD_ISSET(fd2, &amp;readfds)) {
            nbytes = read(fd2, buf2 + buf2_avail,
                          BUF_SIZE - buf2_avail);
            if (nbytes &lt; 1)
                SHUT_FD2;
            else
                buf2_avail += nbytes;
        }
        if (fd1 &gt; 0 &amp;&amp; FD_ISSET(fd1, &amp;writefds) &amp;&amp; buf2_avail &gt; 0) {
            nbytes = write(fd1, buf2 + buf2_written,
                           buf2_avail - buf2_written);
            if (nbytes &lt; 1)
                SHUT_FD1;
            else
                buf2_written += nbytes;
        }
        if (fd2 &gt; 0 &amp;&amp; FD_ISSET(fd2, &amp;writefds) &amp;&amp; buf1_avail &gt; 0) {
            nbytes = write(fd2, buf1 + buf1_written,
                           buf1_avail - buf1_written);
            if (nbytes &lt; 1)
                SHUT_FD2;
            else
                buf1_written += nbytes;
        }
        /* Check if write data has caught read data.  */
        if (buf1_written == buf1_avail)
            buf1_written = buf1_avail = 0;
        if (buf2_written == buf2_avail)
            buf2_written = buf2_avail = 0;
        /* One side has closed the connection, keep
           writing to the other side until empty.  */
        if (fd1 &lt; 0 &amp;&amp; buf1_avail - buf1_written == 0)
            SHUT_FD2;
        if (fd2 &lt; 0 &amp;&amp; buf2_avail - buf2_written == 0)
            SHUT_FD1;
    }
    exit(EXIT_SUCCESS);
}
</pre>
<p>The above program properly forwards most kinds of TCP connections including OOB signal data transmitted by <b>telnet</b> servers. It handles the tricky problem of having data flow in both directions simultaneously. You might think it more efficient to use a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) call and devote a thread to each stream. This becomes more tricky than you might suspect. Another idea is to set nonblocking I/O using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). This also has its problems because you end up using inefficient timeouts.</p>
<p>The program does not handle more than one simultaneous connection at a time, although it could easily be extended to do this with a linked list of buffers—one for each connection. At the moment, new connections cause the current connection to be dropped.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>

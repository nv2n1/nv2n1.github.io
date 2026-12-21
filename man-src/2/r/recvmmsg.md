---

title: "recvmmsg(2)"
name: "recvmmsg"
section: "2"
letter: "r"
url: "/docs/linux/man/2-recvmmsg/"
description: "recvmmsg – receive multiple messages on a socket"
---

<p>recvmmsg – receive multiple messages on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;sys/socket.h&gt;
int recvmmsg(unsigned int n;
             int sockfd, struct mmsghdr msgvec[n], unsigned int n,
             int flags, struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>recvmmsg</b>() system call is an extension of <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) that allows the caller to receive multiple messages from a socket using a single system call. (This has performance benefits for some applications.) A further extension over <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) is support for a timeout on the receive operation.</p>
<p>The <i>sockfd</i> argument is the file descriptor of the socket to receive data from.</p>
<p>The <i>msgvec</i> argument is a pointer to an array of <i>mmsghdr</i> structures. The size of this array is specified in <i>n</i>.</p>
<p>The <i>mmsghdr</i> structure is defined in <i>&lt;sys/socket.h&gt;</i> as:</p>

<pre>struct mmsghdr {
    struct msghdr msg_hdr;  /* Message header */
    unsigned int  msg_len;  /* Number of received bytes for header */
};
</pre><p>The <i>msg_hdr</i> field is a <i>msghdr</i> structure, as described in <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2). The <i>msg_len</i> field is the number of bytes returned for the message in the entry. This field has the same value as the return value of a single <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) on the header.</p>
<p>The <i>flags</i> argument contains flags ORed together. The flags are the same as documented for <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), with the following addition:</p>
<dl> 
<dt><b>MSG_WAITFORONE</b> (since Linux 2.6.34)</dt> 
<dd>Turns on <b>MSG_DONTWAIT</b> after the first message has been received.</dd>
</dl>
<p>The <i>timeout</i> argument points to a <i>struct timespec</i> (see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)) defining a timeout (seconds plus nanoseconds) for the receive operation (<i>but see BUGS!</i>). (This interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the blocking interval may overrun by a small amount.) If <i>timeout</i> is NULL, then the operation blocks indefinitely.</p>
<p>A blocking <b>recvmmsg</b>() call blocks until <i>n</i> messages have been received or until the timeout expires. A nonblocking call reads as many messages as are available (up to the limit specified by <i>n</i>) and returns immediately.</p>
<p>On return from <b>recvmmsg</b>(), successive elements of <i>msgvec</i> are updated to contain information about each received message: <i>msg_len</i> contains the size of the received message; the subfields of <i>msg_hdr</i> are updated as described in <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2). The return value of the call indicates the number of elements of <i>msgvec</i> that have been updated.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>recvmmsg</b>() returns the number of messages received in <i>msgvec</i>; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Errors are as for <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2). In addition, the following error can occur:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>timeout</i> is invalid.</dd>
</dl>
<p>See also BUGS.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.33, glibc 2.12.</p> <h2>BUGS</h2>
<p>The <i>timeout</i> argument does not work as intended. The timeout is checked only after the receipt of each datagram, so that if up to <i>n-1</i> datagrams are received before the timeout expires, but then no further datagrams are received, the call will block forever.</p>
<p>If an error occurs after at least one message has been received, the call succeeds, and returns the number of messages received. The error code is expected to be returned on a subsequent call to <b>recvmmsg</b>(). In the current implementation, however, the error code can be overwritten in the meantime by an unrelated network event on a socket, for example an incoming ICMP packet.</p> <h2>EXAMPLES</h2>
<p>The following program uses <b>recvmmsg</b>() to receive multiple messages on a socket and stores them in multiple buffers. The call returns if all buffers are filled or if the timeout specified has expired.</p>
<p>The following snippet periodically generates UDP datagrams containing a random number:</p>

<pre>$<b> while true; do echo $RANDOM &gt; /dev/udp/127.0.0.1/1234;</b>
<b>      sleep 0.25; done</b>
</pre><p>These datagrams are read by the example application, which can give the following output:</p>

<pre>$<b> ./a.out</b>
5 messages received
1 11782
2 11345
3 304
4 13514
5 28421
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;arpa/inet.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;time.h&gt;
int
main(void)
{
#define VLEN 10
#define BUFSIZE 200
#define TIMEOUT 1
    int                 sockfd, retval;
    char                bufs[VLEN][BUFSIZE+1];
    struct iovec        iovecs[VLEN];
    struct mmsghdr      msgs[VLEN];
    struct timespec     timeout;
    struct sockaddr_in  addr;
    sockfd = socket(AF_INET, SOCK_DGRAM, 0);
    if (sockfd == -1) {
        perror(&quot;socket()&quot;);
        exit(EXIT_FAILURE);
    }
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons(1234);
    if (bind(sockfd, (struct sockaddr *) &amp;addr, sizeof(addr)) == -1) {
        perror(&quot;bind()&quot;);
        exit(EXIT_FAILURE);
    }
    memset(msgs, 0, sizeof(msgs));
    for (size_t i = 0; i &lt; VLEN; i++) {
        iovecs[i].iov_base         = bufs[i];
        iovecs[i].iov_len          = BUFSIZE;
        msgs[i].msg_hdr.msg_iov    = &amp;iovecs[i];
        msgs[i].msg_hdr.msg_iovlen = 1;
    }
    timeout.tv_sec = TIMEOUT;
    timeout.tv_nsec = 0;
    retval = recvmmsg(sockfd, msgs, VLEN, 0, &amp;timeout);
    if (retval == -1) {
        perror(&quot;recvmmsg()&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;%d messages received\n&quot;, retval);
    for (size_t i = 0; i &lt; retval; i++) {
        bufs[i][msgs[i].msg_len] = 0;
        printf(&quot;%zu %s&quot;, i+1, bufs[i]);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>

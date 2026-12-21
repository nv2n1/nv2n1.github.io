---

title: "sendmmsg(2)"
name: "sendmmsg"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sendmmsg/"
description: "sendmmsg – send multiple messages on a socket"
---

<p>sendmmsg – send multiple messages on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;sys/socket.h&gt;
int sendmmsg(unsigned int n;
             int sockfd, struct mmsghdr msgvec[n], unsigned int n,
             int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sendmmsg</b>() system call is an extension of <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) that allows the caller to transmit multiple messages on a socket using a single system call. (This has performance benefits for some applications.)</p>
<p>The <i>sockfd</i> argument is the file descriptor of the socket on which data is to be transmitted.</p>
<p>The <i>msgvec</i> argument is a pointer to an array of <i>mmsghdr</i> structures. The size of this array is specified in <i>n</i>.</p>
<p>The <i>mmsghdr</i> structure is defined in <i>&lt;sys/socket.h&gt;</i> as:</p>

<pre>struct mmsghdr {
    struct msghdr msg_hdr;  /* Message header */
    unsigned int  msg_len;  /* Number of bytes transmitted */
};
</pre><p>The <i>msg_hdr</i> field is a <i>msghdr</i> structure, as described in <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2). The <i>msg_len</i> field is used to return the number of bytes sent from the message in <i>msg_hdr</i> (i.e., the same as the return value from a single <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) call).</p>
<p>The <i>flags</i> argument contains flags ORed together. The flags are the same as for <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2).</p>
<p>A blocking <b>sendmmsg</b>() call blocks until <i>n</i> messages have been sent. A nonblocking call sends as many messages as possible (up to the limit specified by <i>n</i>) and returns immediately.</p>
<p>On return from <b>sendmmsg</b>(), the <i>msg_len</i> fields of successive elements of <i>msgvec</i> are updated to contain the number of bytes transmitted from the corresponding <i>msg_hdr</i>. The return value of the call indicates the number of elements of <i>msgvec</i> that have been updated.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sendmmsg</b>() returns the number of messages sent from <i>msgvec</i>; if this is less than <i>n</i>, the caller can retry with a further <b>sendmmsg</b>() call to send the remaining messages.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Errors are as for <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2). An error is returned only if no datagrams could be sent. See also BUGS.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.0, glibc 2.14.</p> <h2>NOTES</h2>
<p>The value specified in <i>n</i> is capped to <b>UIO_MAXIOV</b> (1024).</p> <h2>BUGS</h2>
<p>If an error occurs after at least one message has been sent, the call succeeds, and returns the number of messages sent. The error code is lost. The caller can retry the transmission, starting at the first failed message, but there is no guarantee that, if an error is returned, it will be the same as the one that was lost on the previous call.</p> <h2>EXAMPLES</h2>
<p>The example below uses <b>sendmmsg</b>() to send <i>onetwo</i> and <i>three</i> in two distinct UDP datagrams using one system call. The contents of the first datagram originates from a pair of buffers.</p>

<pre>#define _GNU_SOURCE
#include &lt;arpa/inet.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
int
main(void)
{
    int                 retval;
    int                 sockfd;
    struct iovec        msg1[2], msg2;
    struct mmsghdr      msg[2];
    struct sockaddr_in  addr;
    sockfd = socket(AF_INET, SOCK_DGRAM, 0);
    if (sockfd == -1) {
        perror(&quot;socket()&quot;);
        exit(EXIT_FAILURE);
    }
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons(1234);
    if (connect(sockfd, (struct sockaddr *) &amp;addr, sizeof(addr)) == -1) {
        perror(&quot;connect()&quot;);
        exit(EXIT_FAILURE);
    }
    memset(msg1, 0, sizeof(msg1));
    msg1[0].iov_base = &quot;one&quot;;
    msg1[0].iov_len = 3;
    msg1[1].iov_base = &quot;two&quot;;
    msg1[1].iov_len = 3;
    memset(&amp;msg2, 0, sizeof(msg2));
    msg2.iov_base = &quot;three&quot;;
    msg2.iov_len = 5;
    memset(msg, 0, sizeof(msg));
    msg[0].msg_hdr.msg_iov = msg1;
    msg[0].msg_hdr.msg_iovlen = 2;
    msg[1].msg_hdr.msg_iov = &amp;msg2;
    msg[1].msg_hdr.msg_iovlen = 1;
    retval = sendmmsg(sockfd, msg, 2, 0);
    if (retval == -1)
        perror(&quot;sendmmsg()&quot;);
    else
        printf(&quot;%d messages sent\n&quot;, retval);
    exit(0);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-recvmmsg/">recvmmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>

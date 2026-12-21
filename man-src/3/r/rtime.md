---
title: "rtime(3)"
name: "rtime"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtime/"
description: "rtime – get time from a remote machine"
---

<p>rtime – get time from a remote machine</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/auth_des.h&gt;
int rtime(struct sockaddr_in *addrp, struct rpc_timeval *timep,
          struct rpc_timeval *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This function uses the Time Server Protocol as described in RFC 868 to obtain the time from a remote machine.</p>
<p>The Time Server Protocol gives the time in seconds since 00:00:00 UTC, 1 Jan 1900, and this function subtracts the appropriate constant in order to convert the result to seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</p>
<p>When <i>timeout</i> is non-NULL, the udp/time socket (port 37) is used. Otherwise, the tcp/time socket (port 37) is used.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned, and the obtained 32-bit time value is stored in <i>timep-&gt;tv_sec</i>. In case of error -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>All errors for underlying functions (<b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2)) can occur. Moreover:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>The number of returned bytes is not 4.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The waiting time as defined in timeout has expired.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rtime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>NOTES</h2>
<p>Only IPv4 is supported.</p>
<p>Some <i>in.timed</i> versions support only TCP. Try the example program with <i>use_tcp</i> set to 1.</p> <h2>BUGS</h2>
<p><b>rtime</b>() in glibc 2.2.5 and earlier does not work properly on 64-bit machines.</p> <h2>EXAMPLES</h2>
<p>This example requires that port 37 is up and open. You may check that the time entry within <i>/etc/inetd.conf</i> is not commented out.</p>
<p>The program connects to a computer called &quot;linux&quot;. Using &quot;localhost&quot; does not work. The result is the localtime of the computer &quot;linux&quot;.</p>

<pre>#include &lt;errno.h&gt;
#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
#include &lt;rpc/auth_des.h&gt;
static int use_tcp = 0;
static const char servername[] = &quot;linux&quot;;
int
main(void)
{
    int                 ret;
    time_t              t;
    struct hostent      *hent;
    struct rpc_timeval  time1 = {0, 0};
    struct rpc_timeval  timeout = {1, 0};
    struct sockaddr_in  name;
    memset(&amp;name, 0, sizeof(name));
    sethostent(1);
    hent = gethostbyname(servername);
    memcpy(&amp;name.sin_addr, hent-&gt;h_addr, hent-&gt;h_length);
    ret = rtime(&amp;name, &amp;time1, use_tcp ? NULL : &amp;timeout);
    if (ret &lt; 0)
        perror(&quot;rtime error&quot;);
    else {
        t = time1.tv_sec;
        printf(&quot;%s\n&quot;, ctime(&amp;t));
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b>ntpdate</b>(1), <b>inetd</b>(8)</p>

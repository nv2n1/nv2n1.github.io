---

title: "ares_getsock(3)"
name: "ares_getsock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_getsock/"
description: "ares_getsock – get socket descriptors to wait on (deprecated)"
---

<p>ares_getsock – get socket descriptors to wait on (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_getsock(const ares_channel_t *channel, ares_socket_t *socks,
                 int numsocks);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_getsock</b> function retrieves the set of socket descriptors which the calling application should wait on for reading and/or writing for the processing of name service queries pending on the name service channel identified by <i>channel</i>. Socket descriptors will be set in the socket descriptor array pointed to by <i>socks</i>. <i>numsocks</i> is the size of the given array in number of ints.</p>
<p>This function can only return information up to 16 sockets. If more are in use, they are simply not reported back.</p> <h2>RETURN VALUES</h2>
<p><b>ares_getsock</b> returns a bitmask for what actions to wait for on the different sockets. The ares.h header file provides these convenience macros to extract the information appropriately:</p>

<pre>#define ARES_GETSOCK_MAXNUM 16 /* ares_getsock() can return info about
                                  this many sockets */
#define ARES_GETSOCK_READABLE(bits,num) (bits &amp; (1&lt;&lt; (num)))
#define ARES_GETSOCK_WRITABLE(bits,num) (bits &amp; (1 &lt;&lt; ((num) +                                          ARES_GETSOCK_MAXNUM)))</pre> <h2>NOTES</h2>
<p>This function was added in c-ares 1.3.1 and deprecated in c-ares 1.20.0 due to the implementation of <b>ARES_OPT_MAX_UDP_QUERIES</b> which makes it likely to exceed 16 open file descriptors.</p>
<p>It is recommended to use <b>ARES_OPT_EVENT_THREAD</b> passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i> or to use socket state callbacks (<b>ARES_OPT_SOCK_STATE_CB</b>) registered via <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a></b>(3), <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a></b>(3), <b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3)</p>

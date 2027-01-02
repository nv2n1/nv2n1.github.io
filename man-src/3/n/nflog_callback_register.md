---
title: "nflog_callback_register(3)"
name: "nflog_callback_register"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nflog_callback_register/"
description: "nflog_fd, nflog_callback_register, nflog_handle_packet, nflog_bind_group, nflog_unbind_group, nflog_set_mode, nflog_set_timeout, nflog_set_qthresh, nflog_set_nlbufsiz, nflog_set_flags – Group handling"
---

<p>nflog_fd, nflog_callback_register, nflog_handle_packet, nflog_bind_group, nflog_unbind_group, nflog_set_mode, nflog_set_timeout, nflog_set_qthresh, nflog_set_nlbufsiz, nflog_set_flags – Group handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;libnetfilter_log/libnetfilter_log.h&gt;
int nflog_fd (struct nflog_handle *h)
int nflog_callback_register (struct nflog_g_handle *gh, nflog_callback *cb, void *data)
int nflog_handle_packet (struct nflog_handle *h, char *buf, int len)
struct nflog_g_handle * nflog_bind_group (struct nflog_handle *h, uint16_t num)
int nflog_unbind_group (struct nflog_g_handle *gh)
int nflog_set_mode (struct nflog_g_handle *gh, uint8_t mode, uint32_t range)
int nflog_set_timeout (struct nflog_g_handle *gh, uint32_t timeout)
int nflog_set_qthresh (struct nflog_g_handle *gh, uint32_t qthresh)
int nflog_set_nlbufsiz (struct nflog_g_handle *gh, uint32_t nlbufsiz)
int nflog_set_flags (struct nflog_g_handle *gh, uint16_t flags)</code></pre><h2>Detailed Description</h2>
<p>Once libnetfilter_log library has been initialised (See <b>LibrarySetup</b>), it is possible to bind the program to a specific group. This can be done using <b>nflog_bind_group()</b>.</p>

<p>The group can then be tuned via <b>nflog_set_mode()</b> among many others.</p>

<p>Here's a little code snippet that binds to the group 100:</p>

<pre>        printf(&quot;binding this socket to group 100\0);
        gh = nflog_bind_group(h, 100);
        if (!gh) {
                fprintf(stderr, &quot;no handle for group 100\0);
                exit(1);
        }
        printf(&quot;setting copy_packet mode\0);
        if (nflog_set_mode(gh, NFULNL_COPY_PACKET, 0xffff) &lt; 0) {
                fprintf(stderr, &quot;can't set packet copy mode\0);
                exit(1);
        }
</pre>
<p>Next step is the handling of incoming packets which can be done via a loop:</p>

<pre>        fd = nflog_fd(h);
        while ((rv = recv(fd, buf, sizeof(buf), 0)) &amp;&amp; rv &gt;= 0) {
                printf(&quot;pkt received (len=%u)\0, rv);
                nflog_handle_packet(h, buf, rv);
        }</pre>
<p>Data and information about the packet can be fetched by using message parsing functions.</p>
<p><b>See also:</b></p>
<p><b>LibrarySetup</b> man page (<b>man nflog_open</b>)
<br/>
<b>Parsing</b> man page (<b>man nflog_get_gid</b>)</p> <h2>Function Documentation</h2> <h3>struct nflog_g_handle * nflog_bind_group (struct nflog_handle * h, uint16_t num)</h3>
<p>nflog_bind_group - bind a new handle to a specific group number.</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter log handle obtained via call to <b>nflog_open()</b>
<br/>
<i>num</i> the number of the group to bind to</p>
<p><b>Returns</b></p>
<p>an nflog_g_handle for the newly created group or NULL on failure.</p>
<p><b>Errors</b></p>
<p><b>EBUSY</b> This process has already binded to the group
<br/>
<b>EOPNOTSUPP</b> Request rejected by kernel. Another process has already binded to the group, or this process is not running as root</p>
<p>Definition at line <b>464</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_callback_register (struct nflog_g_handle * gh, nflog_callback * cb, void * data)</h3>
<p>nflog_callback_register - register function to process packets</p>

<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>
<br/>
<i>cb</i> callback function to call for each logged packet
<br/>
<i>data</i> custom data to pass to the callback function</p>
<p><b>Returns</b></p>
<p>0</p>
<p>Definition at line <b>343</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_fd (struct nflog_handle * h)</h3>
<p>nflog_fd - get the file descriptor associated with the nflog handler</p>
<p><b>Parameters</b></p>
<p><i>h</i> handler obtained via call to <b>nflog_open()</b></p>
<p><b>Returns</b></p>
<p>a file descriptor for the netlink connection associated with the given log connection handle. The file descriptor can then be used for receiving the logged packets for processing.</p>
<p>Definition at line <b>245</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_handle_packet (struct nflog_handle * h, char * buf, int len)</h3>
<p>nflog_handle_packet - handle a packet received from the nflog subsystem</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter log handle obtained via call to <b>nflog_open()</b>
<br/>
<i>buf</i> nflog data received from the kernel
<br/>
<i>len</i> length of packet data in buffer</p>
<p>Triggers an associated callback for each packet contained in <b>buf</b>. Data can be read from the queue using <b>nflog_fd()</b> and <b>recv()</b>. See example code in the Detailed Description.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 if either the callback returned -ve or <b>buf</b> contains corrupt data. <b>errno</b> is not reliably set: caller should zeroise first if interested.</p>
<p>Definition at line <b>366</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_set_flags (struct nflog_g_handle * gh, uint16_t flags)</h3>
<p>nflog_set_flags - set the nflog flags for this group</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>.
<br/>
<i>flags</i> Flags that you want to set</p>
<p>There are two existing flags:</p>

<pre> - NFULNL_CFG_F_SEQ: This enables local nflog sequence numbering.
 - NFULNL_CFG_F_SEQ_GLOBAL: This enables global nflog sequence numbering.
 - NFULNL_CFG_F_CONNTRACK: This enables to acquire related conntrack.
</pre>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>664</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_set_mode (struct nflog_g_handle * gh, uint8_t mode, uint32_t range)</h3>
<p>nflog_set_mode - set the amount of packet data that nflog copies to userspace</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>.
<br/>
<i>mode</i> the part of the packet that we are interested in
<br/>
<i>range</i> size of the packet that we want to get</p>
<p>Sets the amount of data to be copied to userspace for each packet logged to the given group.</p>

<ul> <li>NFULNL_COPY_NONE - do not copy any data</li> <li>NFULNL_COPY_META - copy only packet metadata</li> <li>NFULNL_COPY_PACKET - copy entire packet</li>
</ul>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>534</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_set_nlbufsiz (struct nflog_g_handle * gh, uint32_t nlbufsiz)</h3>
<p>nflog_set_nlbufsiz - set the size of the nflog buffer for this group</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>.
<br/>
<i>nlbufsiz</i> Size of the nflog buffer</p>
<p>This function sets the size (in bytes) of the buffer that is used to stack log messages in nflog.</p>

<p><b>Warning</b></p>
<p>The use of this function is strongly discouraged. The default buffer size (which is one memory page) provides the optimum results in terms of performance. Do not use this function in your applications.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>627</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_set_qthresh (struct nflog_g_handle * gh, uint32_t qthresh)</h3>
<p>nflog_set_qthresh - set the maximum amount of logs in buffer for this group</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>.
<br/>
<i>qthresh</i> Maximum number of log entries</p>
<p>This function determines the maximum number of log entries in the buffer until it is pushed to userspace.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>596</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_set_timeout (struct nflog_g_handle * gh, uint32_t timeout)</h3>
<p>nflog_set_timeout - set the maximum time to push log buffer for this group</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained by call to <b>nflog_bind_group()</b>.
<br/>
<i>timeout</i> Time to wait until the log buffer is pushed to userspace</p>
<p>This function allows one to set the maximum time that nflog waits until it pushes the log buffer to userspace if no new logged packets have occured. Basically, nflog implements a buffer to reduce the computational cost of delivering the log message to userspace.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>569</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_unbind_group (struct nflog_g_handle * gh)</h3>
<p>nflog_unbind_group - unbind a group handle.</p>
<p><b>Parameters</b></p>
<p><i>gh</i> Netfilter log group handle obtained via <b>nflog_bind_group()</b></p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>506</b> of file <b>libnetfilter_log.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_log from the source code.</p>

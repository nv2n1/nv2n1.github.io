---
title: "lc_channel_sendmsg(3)"
name: "lc_channel_sendmsg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_sendmsg/"
description: "lc_channel_send, lc_channel_sendmsg – send data on a Librecast channel"
---

<p>lc_channel_send, lc_channel_sendmsg – send data on a Librecast channel</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
ssize_t lc_channel_send(lc_channel_t *chan, const void *buf, size_t len, int flags)
ssize_t lc_channel_sendmsg(lc_channel_t *chan, struct msghdr *msg, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>Each of these functions sends data over multicast on the librecast channel <i>chan</i>. They are analogous to the <b><a href="/docs/linux/man/2-send/">send</a></b>(2) and <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) calls.</p>
<p>In addition to the usual flags used with <b><a href="/docs/linux/man/2-send/">send</a></b>(2) and <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) these functions support the following flags:</p>
<dl> 
<dt><b>MSG_DROP</b></dt> 
<dd>This flag causes the packet to be dropped instead of sending. It is used for testing. All normal processing, such as encoding proceeds as usual. Only the final send syscall is skipped. The return value will be the number of bytes that would have been sent.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These calls return the number of bytes received, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-send/">send</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new(3),</b> <b>lc_channel_new</b>(3), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2)</p>

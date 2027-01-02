---
title: "lc_channel_oti_peek(3)"
name: "lc_channel_oti_peek"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_oti_peek/"
description: "lc_channel_oti_peek – peek at OTI header"
---

<p>lc_channel_oti_peek – peek at OTI header</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_channel_oti_peek(lc_channel_t *chan, rq_oti_t *oti, rq_scheme_t *scheme);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_channel_oti_peek</b>() function peeks at the OTI header (RaptorQ FEC Object Transmission Information header - see RFC 6330) in the next packet of the socket bound to channel <i>chan</i> and sets <i>oti</i> and <i>scheme</i> accordingly.</p> <h2>RETURN VALUE</h2>
<p><b>lc_channel_oti_peek</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADMSG</b></dt> 
<dd>The header is malformed, or T does not match the expected value for <i>chan</i>.</dd>
</dl>
<p><i>errno</i> can also be set to any of the errors returned by <b>lc_socket_recv</b>(3)</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_channel_recv</b>(3), <b>lc_channel_coding_set</b>(3), <b>lc_socket_recv</b>(3) <b>rq_pid2sbn</b>(3), <b>rq_pid2esi</b>(3), <b>rq_pidset</b>(3), <b>rq_pidsetsbn</b>(3), <b>rq_pidsetesi</b>(3), <b>lcrq</b>(7)</p>

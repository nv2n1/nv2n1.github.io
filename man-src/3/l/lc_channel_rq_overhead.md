---
title: "lc_channel_rq_overhead(3)"
name: "lc_channel_rq_overhead"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_rq_overhead/"
description: "lc_ctx_coding_set, lc_channel_rq_overhead – set Librecast RaptorQ overhead packets"
---

<p>lc_ctx_coding_set, lc_channel_rq_overhead – set Librecast RaptorQ overhead packets</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_ctx_rq_overhead(lc_ctx_t *ctx, int overhead);
int lc_channel_rq_overhead(lc_channel_t *chan, int overhead);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_ctx_rq_overhead</b>() sets the default overhead packets for channels subsequently created using context <i>ctx</i>.</p>
<p><b>lc_channel_rq_overhead</b>() sets RaptorQ overhead packets for a Librecast channel, <i>chan</i>, overriding any defaults inherited from the parent Librecast context.</p>
<p><i>chan</i> is a pointer to a Librecast channel.</p>
<p>The <i>overhead</i> argument is the number of overhead packets to send in a single call to <i>lc_channel_send(3)</i> or <i>lc_channel_sendmsg(3) .</i> If &gt;= 0, a single call to a sending function with LC_CODE_FEC_RQ enabled will cause K' + overhead packets to be sent.</p>
<p>If &lt; 0, no automatic sending will occur.</p> <h2>RETURN VALUE</h2>
<p>Returns the new overhead value.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_channel_send</b>(3), <b>lc_channel_sendmsg</b>(3), <b>lc_channel_set_sym_key</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b>lc_socket_recv</b>(3)</p>

---
title: "lc_channel_coding_set(3)"
name: "lc_channel_coding_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_coding_set/"
description: "lc_ctx_coding_set, lc_channel_coding_set – set Librecast channel encoding options"
---

<p>lc_ctx_coding_set, lc_channel_coding_set – set Librecast channel encoding options</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_ctx_coding_set(lc_ctx_t *ctx, int coding);
int lc_channel_coding_set(lc_channel_t *chan, int coding);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_ctx_coding_set</b>() sets the default encoding options for sockets and channels subsequently created using context <i>ctx</i>.</p>
<p><b>lc_channel_coding_set</b>() sets encoding options for a Librecast channel, <i>chan</i>, overriding any defaults inherited from the parent Librecast context.</p>
<p><i>chan</i> is a pointer to a Librecast channel.</p>
<p>The <i>coding</i> argument can include the bitwise OR of any of the following coding options:</p>
<dl> 
<dt><b>LC_CODE_SYMM</b></dt> 
<dd>Enable symmetric key encryption. Requires that a symmetric key has been assigned to the Channel with <i>lc_channel_set_sym_key(3)</i></dd> 
<dt><b>LC_CODE_FEC_RQ</b></dt> 
<dd>Enables RaptorQ Forwards Error Correction (FEC). Calling <i>lc_channel_send(3)</i> as normal encodes the data to be sent. Subsequent calls to <i>lc_channel_send()</i> with <i>buf</i> == NULL will send the next symbol/packet. To receive, call <i>lc_channel_coding_set (chan, LC_CODE_FEC_RQ)</i> on the receiver and then <i>lc_channel_recv().</i> Encodings are per channel, not per socket, so it is necessary to use <i>lc_channel_recv(),</i> not <i>lc_socket_recv(3).</i></dd> 
<dt><b>LC_CODE_FEC_RAND</b></dt> 
<dd>Requires <b>LC_CODE_FEC_RQ.</b> Use random symbols instead of sequential ESIs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current value of the channel coding options.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_channel_send</b>(3), <b>lc_channel_set_sym_key</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b>lc_socket_recv</b>(3)</p>

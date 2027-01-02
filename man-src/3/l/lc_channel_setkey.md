---
title: "lc_channel_setkey(3)"
name: "lc_channel_setkey"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_setkey/"
description: "lc_ctx_getkey, lc_ctx_setkey, lc_channel_getkey, lc_channel_setkey – set Librecast channel encoding options"
---

<p>lc_ctx_getkey, lc_ctx_setkey, lc_channel_getkey, lc_channel_setkey – set Librecast channel encoding options</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_ctx_getkey(lc_ctx_t *ctx, lc_key_t *key, int type);
int lc_ctx_setkey(lc_ctx_t *ctx, lc_key_t *key, int type);
int lc_channel_getkey(lc_channel_t *chan, lc_key_t *key, int type);
int lc_channel_setkey(lc_channel_t *chan, lc_key_t *key, int type);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>These functions get or set keys for a Librecast context <i>ctx</i> or channel <i>chan</i>.</p>
<p><i>is</i>a<i>pointer</i>to<i>an</i>lc_key_t<i>structure.</i> The set functions will use this to set the key on the context or channel, and the set functions will return a copy of the current key in this structure.</p>
<p>The <i>type</i> argument must be one of the following options:</p>
<dl> 
<dt><b>LC_CODE_SYMM</b></dt> 
<dd>Symmetric key.</dd> 
<dt><b>LC_CODE_PUBK</b></dt> 
<dd>Public key.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These functions return zero on success. On error, -1 is returned and <b>errno</b> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lc_ctx_coding_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_channel_coding_set</b>(3), <b>lc_channel_send</b>(3), <b>lc_channel_set_sym_key</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b>lc_socket_recv</b>(3)</p>

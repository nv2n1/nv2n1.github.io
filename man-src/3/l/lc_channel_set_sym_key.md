---
title: "lc_channel_set_sym_key(3)"
name: "lc_channel_set_sym_key"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_set_sym_key/"
description: "lc_ctx_set_sym_key, lc_ctx_set_pub_key, lc_channel_set_sym_key, lc_channel_set_pub_key – set Librecast channel encoding keys"
---

<p>lc_ctx_set_sym_key, lc_ctx_set_pub_key, lc_channel_set_sym_key, lc_channel_set_pub_key – set Librecast channel encoding keys</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_ctx_set_sym_key(lc_ctx_t *ctx, unsigned char *key, size_t len);
int lc_ctx_set_pub_key(lc_ctx_t *ctx, unsigned char *key, size_t len);
int lc_channel_set_sym_key(lc_channel_t *chan, unsigned char *key, size_t len);
int lc_channel_set_pub_key(lc_channel_t *chan, unsigned char *key, size_t len");"</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>These functions set encryption keys for a Librecast context <i>ctx</i> or channel <i>chan</i>.</p>
<p>The <b>lc_ctx_set_sym_key</b>() function sets a symmetric <i>key</i> of length <i>len</i> on a Librecast context. This key will be used by default by any channels subsequently created using the context. Any existing channels will retain their existing key.</p>
<p>The <b>lc_ctx_set_pub_key</b>() function sets a public <i>key</i> of length <i>len</i> on a Librecast context. This key will be used by default by any channels subsequently created using the context. Any existing channels will retain their existing key.</p>
<p>The <b>lc_channel_set_sym_key</b>() function sets a symmetric <i>key</i> of length <i>len</i> on a Librecast channel.</p>
<p>The <b>lc_channel_set_pub_key</b>() function sets a public <i>key</i> of length <i>len</i> on a Librecast channel.</p> <h2>RETURN VALUE</h2>
<p>These functions return zero on success. On error, -1 is returned and <b>errno</b> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lc_ctx_coding_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_channel_coding_set</b>(3), <b>lc_channel_send</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b>lc_socket_recv</b>(3)</p>

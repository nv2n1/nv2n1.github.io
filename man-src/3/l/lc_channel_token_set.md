---
title: "lc_channel_token_set(3)"
name: "lc_channel_token_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_token_set/"
description: "lc_channel_token_set – set token for channel"
---

<p>lc_channel_token_set – set token for channel</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
void lc_channel_token_set(lc_channel_t *chan, lc_token_t *token);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_channel_token_set</b>() sets <i>token</i> as the capability token to use when sending on channel <i>chan</i>.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_keyring_add</b>(3), <b>lc_keyring_del</b>(3), <b>lc_keyring_init</b>(3), <b>lc_keyring_free</b>(3), <b>lc_channel_filter_set</b>(3), <b>lc_channel_new</b>(3)</p>

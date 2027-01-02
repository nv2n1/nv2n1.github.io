---
title: "lc_channel_filter_set(3)"
name: "lc_channel_filter_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_filter_set/"
description: "lc_channel_filter_set – set filter for channel"
---

<p>lc_channel_filter_set – set filter for channel</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
void lc_channel_filter_set(lc_channel_t *chan, lc_filter_t *filter);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_channel_filter_set</b>() applies <i>filter</i> to the channel <i>chan</i> for receiving.</p>
<p>Packets which do not match this filter will be dropped silently, and calls to recv functions like <b>lc_channel_recv</b>(3) will not return until a packet is received which passes the filter.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_keyring_add</b>(3), <b>lc_keyring_del</b>(3), <b>lc_keyring_init</b>(3), <b>lc_keyring_free</b>(3), <b>lc_channel_token_set</b>(3), <b>lc_channel_new</b>(3)</p>

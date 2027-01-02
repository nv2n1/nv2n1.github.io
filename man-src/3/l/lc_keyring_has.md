---
title: "lc_keyring_has(3)"
name: "lc_keyring_has"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_keyring_has/"
description: "lc_keyring_has – search keyring for key"
---

<p>lc_keyring_has – search keyring for key</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
int lc_keyring_has(lc_keyring_t *keyring, uint8_t *key);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>Searches <i>keyring</i> for <i>key</i>.</p> <h2>RETURN VALUE</h2>
<p><b>lc_keyring_has</b>() returns -1 if <i>key</i> is found on keyring, or 0 if not found.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_keyring_init</b>(3), <b>lc_keyring_free</b>(3), <b>lc_keyring_has</b>(3), <b>lc_channel_filter_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_keypair_new</b>(3),</p>

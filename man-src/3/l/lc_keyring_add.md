---
title: "lc_keyring_add(3)"
name: "lc_keyring_add"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_keyring_add/"
description: "lc_keyring_add, lc_keyring_del – add and remove keys to/from a keyring"
---

<p>lc_keyring_add, lc_keyring_del – add and remove keys to/from a keyring</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
int lc_keyring_add(lc_keyring_t *keyring, uint8_t *key);
int lc_keyring_del(lc_keyring_t *keyring, uint8_t *key);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_keyring_add</b>() adds <i>key</i> to <i>keyring</i>.</p>
<p><b>lc_keyring_del</b>() removes <i>key</i> from <i>keyring</i>.</p>
<p><i>keyring</i> is a pointer to the keyring to manage.</p>
<p><i>key</i> is a pointer to the key to add.</p> <h2>RETURN VALUE</h2>
<p>These functions return 0 if the call succeeds, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>lc_keyring_add</b> can fail with the following errors:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space to add key. Keyring is full.</dd>
</dl>
<p><b>lc_keyring_del</b> can fail with the following errors:</p>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The requested key could not be found.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lc_keyring_init</b>(3), <b>lc_keyring_free</b>(3), <b>lc_keyring_has</b>(3), <b>lc_channel_filter_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_keypair_new</b>(3),</p>

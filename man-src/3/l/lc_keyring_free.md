---
title: "lc_keyring_free(3)"
name: "lc_keyring_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_keyring_free/"
description: "lc_keyring_init – initialize keyring"
---

<p>lc_keyring_init – initialize keyring</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
int lc_keyring_init(lc_keyring_t *keyring, size_t nkeys);
void lc_keyring_free(lc_keyring_t *keyring);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_keyring_init</b>() initializes a keyring for use with tokens and filters.</p>
<p><b>lc_keyring_free</b>() frees the storage allocated by <b>lc_keyring_init</b>().</p>
<p><i>keyring</i> is a pointer to the keyring to initialize.</p>
<p><i>nkeys</i> is the number of keys to allocate space for.</p> <h2>RETURN VALUE</h2>
<p><b>lc_keyring_init</b>() returns 0 if the call succeeds, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>lc_keyring_init</b>() can fail with the following error:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lc_keyring_add</b>(3), <b>lc_keyring_del</b>(3), <b>lc_keyring_has</b>(3), <b>lc_channel_filter_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_keypair_new</b>(3), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)</p>

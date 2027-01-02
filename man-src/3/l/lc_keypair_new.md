---
title: "lc_keypair_new(3)"
name: "lc_keypair_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_keypair_new/"
description: "lc_keypair_new – create new keypair"
---

<p>lc_keypair_new – create new keypair</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
int lc_keypair_new(lc_keypair_t *keypair, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_keypair_new</b>() creates a new signing or encryption keypair.</p>
<p>The new keypair will be returned in <i>keypair</i>.</p>
<p><i>flags</i> can be any of the following:</p>
<dl> 
<dt><b>LC_KEY_SIG</b></dt> 
<dd>Generate a signing keypair.</dd> 
<dt><b>LC_KEY_ENC</b></dt> 
<dd>Generate an encryption keypair.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>lc_keypair_new</b>() returns 0 if the call succeeds, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>lc_keypair_new</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Key generation failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lc_keyring_init</b>(3), <b>lc_keyring_free</b>(3), <b>lc_keyring_add</b>(3), <b>lc_keyring_del</b>(3), <b>lc_token_new</b>(3)</p>

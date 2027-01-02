---
title: "lc_token_new(3)"
name: "lc_token_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_token_new/"
description: "lc_token_new – create and sign capability token"
---

<p>lc_token_new – create and sign capability token</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/key.h&gt;
int lc_token_new(lc_token_t *token, lc_keypair_t *signing_key, uint8_t *bearer_key,
	lc_channel_t *chan ,uint8_t capbits ,uint64_t valid_sec);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_token_new</b>() creates and signs a new capability token.</p>
<p><i>token</i> is a pointer to the token to sign.</p>
<p><i>signing_key</i> is a pointer to the signing keypair, created with <b>lc_keypair_new</b>(3).</p>
<p><i>bearer_key</i> is a pointer to the public key of the bearer of the token. The bearer is the entity using the token for sending.</p>
<p><i>chan</i> is a pointer to the Librecast channel for which the token will be valid.</p>
<p><i>capbits</i> is an 8-bit arbitrary value representing the capabilities to issue. These have no intrinsic meaning and are defined by the caller.</p>
<p><i>valid_sec</i> is an unsigned 64-bit value representing the number of seconds from now that the token will be valid for.</p> <h2>RETURN VALUE</h2>
<p><b>lc_socket_new</b>() returns 0 if the call succeeds, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>lc_token_new</b>() can fail with the following errors:</p>
<dl> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>Signing the token failed.</dd>
</dl>
<p><b>lc_token_new</b>() could also fail with any of the errors listed in <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_token_set</b>(3), <b>lc_channel_filter_set</b>(3), <b>lc_channel_new</b>(3), <b>lc_keypair_new</b>(3), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p>

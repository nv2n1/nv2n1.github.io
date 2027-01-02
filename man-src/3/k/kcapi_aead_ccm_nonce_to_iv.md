---
title: "kcapi_aead_ccm_nonce_to_iv(3)"
name: "kcapi_aead_ccm_nonce_to_iv"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_ccm_nonce_to_iv/"
description: "kcapi_aead_ccm_nonce_to_iv – convert CCM nonce into IV"
---

<p>kcapi_aead_ccm_nonce_to_iv – convert CCM nonce into IV</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_aead_ccm_nonce_to_iv(const uint8_t * nonce, uint32_t noncelen, uint8_t ** iv, uint32_t * ivlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>nonce</i></p>
<p>[in] buffer with nonce</p>
<p><i>noncelen</i></p>
<p>[in] length of nonce</p>
<p><i>iv</i></p>
<p>[out] newly allocated buffer with IV</p>
<p><i>ivlen</i></p>
<p>[out] length of IV</p> <h2>DESCRIPTION</h2>
<p>This service function converts a CCM nonce value into an IV usable by the kernel crypto API.</p>
<p>Caller must free iv.</p>
<p><i>return</i> 0 upon success; &lt; 0 upon failure</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>

---
title: "kcapi_kpp_ecdh_setcurve(3)"
name: "kcapi_kpp_ecdh_setcurve"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_ecdh_setcurve/"
description: "kcapi_kpp_ecdh_setcurve – set the ECC curve to be used for ECDH"
---

<p>kcapi_kpp_ecdh_setcurve – set the ECC curve to be used for ECDH</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_kpp_ecdh_setcurve(struct kcapi_handle * handle, unsigned long curve_id);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>curve_id</i></p>
<p>[in] ID of the ECC curve</p> <h2>DESCRIPTION</h2>
<p>With this function, the caller sets the ECC curve for subsequent cipher operations. The curve ID is one of the ECC_CURVE_* identifiers.</p>
<p>Note, this function defines that the subsequent key generation and shared secret operation performs an ECC Diffie-Hellman operation.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>

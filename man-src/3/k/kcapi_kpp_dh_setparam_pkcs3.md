---
title: "kcapi_kpp_dh_setparam_pkcs3(3)"
name: "kcapi_kpp_dh_setparam_pkcs3"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_dh_setparam_pkcs3/"
description: "kcapi_kpp_dh_setparam_pkcs3 – set the PG parameters using PKCS3 format"
---

<p>kcapi_kpp_dh_setparam_pkcs3 – set the PG parameters using PKCS3 format</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_kpp_dh_setparam_pkcs3(struct kcapi_handle * handle, const uint8_t * pkcs3, uint32_t pkcs3len);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>pkcs3</i></p>
<p>[in] parameter buffer in DER format</p>
<p><i>pkcs3len</i></p>
<p>[in] length of key buffer</p> <h2>DESCRIPTION</h2>
<p>With this function, the caller sets the PG parameters for subsequent cipher operations.</p>
<p>The parameter set must be in DER format as follows</p>
<p>SEQUENCE { prime INTEGER ({ dh_get_p }), base INTEGER ({ dh_get_g }) }</p>
<p>The following command generates such parameter set where the output</p> <h2>FILE CONTENT IS HAS THE CORRECT DER STRUCTURE</h2>
<p>openssl dhparam -outform DER -out dhparam.der 2048</p>
<p>Note, this function defines that the subsequent key generation and shared secret operation performs an FFC Diffie-Hellman operation.</p>
<p>After the caller provided the key, the caller may destroy the parameter as it is now maintained by the kernel.</p>
<p><i>return</i> upon success the value of the maximum size for the KPP operation is returned (e.g. the prime size); a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>

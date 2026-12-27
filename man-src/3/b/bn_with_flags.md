---
title: "BN_with_flags(3)"
name: "bn_with_flags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_with_flags/"
description: "BN_copy, BN_dup, BN_with_flags – copy BIGNUMs"
---

<p>BN_copy, BN_dup, BN_with_flags – copy BIGNUMs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BIGNUM *BN_copy(BIGNUM *to, const BIGNUM *from);
 BIGNUM *BN_dup(const BIGNUM *from);
 void BN_with_flags(BIGNUM *dest, const BIGNUM *b, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_copy()</b> copies <b>from</b> to <b>to</b>. <b>BN_dup()</b> creates a new <b>BIGNUM</b> containing the value <b>from</b>.</p>
<p>BN_with_flags creates a <b>temporary</b> shallow copy of <b>b</b> in <b>dest</b>. It places significant restrictions on the copied data. Applications that do no adhere to these restrictions may encounter unexpected side effects or crashes. For that reason use of this function is discouraged. Any flags provided in <b>flags</b> will be set in <b>dest</b> in addition to any flags already set in <b>b</b>. For example this might commonly be used to create a temporary copy of a BIGNUM with the <b>BN_FLG_CONSTTIME</b> flag set for constant time operations. The temporary copy in <b>dest</b> will share some internal state with <b>b</b>. For this reason the following restrictions apply to the use of <b>dest</b>:</p>
<ul> <li><b>dest</b> should be a newly allocated BIGNUM obtained via a call to <b>BN_new()</b>. It should not have been used for other purposes or initialised in any way.</li> <li><b>dest</b> must only be used in &quot;read-only&quot; operations, i.e. typically those functions where the relevant parameter is declared &quot;const&quot;.</li> <li><b>dest</b> must be used and freed before any further subsequent use of <b>b</b></li>
</ul> <h2>RETURN VALUES</h2>
<p><b>BN_copy()</b> returns <b>to</b> on success, NULL on error. <b>BN_dup()</b> returns the new <b>BIGNUM</b>, and NULL on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

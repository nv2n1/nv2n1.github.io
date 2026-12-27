---
title: "DH_new_by_nid(3)"
name: "dh_new_by_nid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_new_by_nid/"
description: "DH_new_by_nid, DH_get_nid – create or get DH named parameters"
---

<p>DH_new_by_nid, DH_get_nid – create or get DH named parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DH *DH_new_by_nid(int nid);
 int DH_get_nid(const DH *dh);</code></pre><h2>DESCRIPTION</h2>
<p><b>DH_new_by_nid()</b> creates and returns a DH structure containing named parameters <b>nid</b>. Currently <b>nid</b> must be <b>NID_ffdhe2048</b>, <b>NID_ffdhe3072</b>, <b>NID_ffdhe4096</b>, <b>NID_ffdhe6144</b>, <b>NID_ffdhe8192</b>, <b>NID_modp_1536</b>, <b>NID_modp_2048</b>, <b>NID_modp_3072</b>, <b>NID_modp_4096</b>, <b>NID_modp_6144</b> or <b>NID_modp_8192</b>.</p>
<p><b>DH_get_nid()</b> determines if the parameters contained in <b>dh</b> match any named safe prime group. It returns the NID corresponding to the matching parameters or <b>NID_undef</b> if there is no match. This function is deprecated.</p> <h2>RETURN VALUES</h2>
<p><b>DH_new_by_nid()</b> returns a set of DH parameters or <b>NULL</b> if an error occurred.</p>
<p><b>DH_get_nid()</b> returns the NID of the matching set of parameters for p and g and optionally q, otherwise it returns <b>NID_undef</b> if there is no match.</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

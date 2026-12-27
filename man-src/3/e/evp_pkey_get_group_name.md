---
title: "EVP_PKEY_get_group_name(3)"
name: "evp_pkey_get_group_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_get_group_name/"
description: "EVP_PKEY_get_group_name – get group name of a key"
---

<p>EVP_PKEY_get_group_name – get group name of a key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_get_group_name(EVP_PKEY *pkey, char *gname, size_t gname_sz,
                             size_t *gname_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_get_group_name()</b> fills in the group name of the <i>pkey</i> into <i>gname</i>, up to at most <i>gname_sz</i> bytes including the ending NUL byte and assigns <i>*gname_len</i> the actual length of the name not including the NUL byte, if <i>pkey</i>'s key type supports it. <i>gname</i> as well as <i>gname_len</i> may individually be NULL, and won't be filled in or assigned in that case.</p> <h2>NOTES</h2>
<p>Among the standard OpenSSL key types, this is only supported for DH, EC and SM2 keys. Other providers may support this for additional key types.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_get_group_name()</b> returns 1 if the group name could be filled in, otherwise 0.</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

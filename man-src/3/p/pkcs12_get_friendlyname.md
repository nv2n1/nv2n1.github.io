---
title: "PKCS12_get_friendlyname(3)"
name: "pkcs12_get_friendlyname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_get_friendlyname/"
description: "PKCS12_get_friendlyname – Retrieve the friendlyname attribute from a PKCS#12 safeBag"
---

<p>PKCS12_get_friendlyname – Retrieve the friendlyname attribute from a PKCS#12 safeBag</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 char *PKCS12_get_friendlyname(PKCS12_SAFEBAG *bag);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_get_friendlyname()</b> retrieves a UTF-8 string representation of the PKCS#9 friendlyName attribute for a PKCS#12 safeBag item.</p>
<p><i>bag</i> is the <b>PKCS12_SAFEBAG</b> to retrieve the attribute from.</p> <h2>RETURN VALUES</h2>
<p>A UTF-8 string, or NULL if the attribute was either not present or an error occurred.</p>
<p>The returned string is allocated by OpenSSL and should be freed by the user.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_add_friendlyname_asc</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

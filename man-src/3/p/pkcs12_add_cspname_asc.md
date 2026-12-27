---
title: "PKCS12_add_CSPName_asc(3)"
name: "pkcs12_add_cspname_asc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_add_cspname_asc/"
description: "PKCS12_add_CSPName_asc – Add a Microsoft CSP Name attribute to a PKCS#12 safeBag"
---

<p>PKCS12_add_CSPName_asc – Add a Microsoft CSP Name attribute to a PKCS#12 safeBag</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 int PKCS12_add_CSPName_asc(PKCS12_SAFEBAG *bag, const char *name, int namelen);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_add_CSPName_asc()</b> adds an ASCII string representation of the Microsoft CSP Name attribute to a PKCS#12 safeBag.</p>
<p><i>bag</i> is the <b>PKCS12_SAFEBAG</b> to add the attribute to.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_add_friendlyname_asc</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

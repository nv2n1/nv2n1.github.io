---
title: "X509_ACERT_add_attr_nconf(3)"
name: "x509_acert_add_attr_nconf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_add_attr_nconf/"
description: "X509_ACERT_add_attr_nconf – Add attributes to X509_ACERT from configuration section"
---

<p>X509_ACERT_add_attr_nconf – Add attributes to X509_ACERT from configuration section</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_add_attr_nconf(CONF *conf, const char *section,
                               X509_ACERT *acert);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_ACERT_add_attr_nconf()</b> adds one or more <b>X509_ATTRIBUTE</b>s to the existing <b>X509_ACERT</b> structure <i>acert</i>. The attributes are read from a <i>section</i> of the <i>conf</i> object.</p>
<p>The give <i>section</i> of the configuration should contain attribute descriptions of the form:</p>

<pre>  attribute_name = value
</pre>
<p>The format of <b>value</b> will vary depending on the <b>attribute_name</b>. <b>value</b> can either be a string value or an <b>ASN1_TYPE</b> object.</p>
<p>To encode an <b>ASN1_TYPE</b> object, use the prefix &quot;ASN1:&quot; followed by the object description that uses the same syntax as <b>ASN1_generate_nconf</b>(3). For example:</p>

<pre> id-aca-group = ASN1:SEQUENCE:ietfattr
 [ietfattr]
 values = SEQUENCE:groups
 [groups]
 1.string = UTF8:mygroup1
</pre> <h2>RETURN VALUES</h2>
<p><b>X509_ACERT_add_attr_nconf()</b> returns 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ASN1_generate_nconf</b>(3).</p> <h2>HISTORY</h2>
<p>The function <b>X509_ACERT_add_attr_nconf()</b> was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

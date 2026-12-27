---
title: "X509V3_EXT_nconf_nid(3)"
name: "x509v3_ext_nconf_nid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509v3_ext_nconf_nid/"
description: "X509V3_EXT_nconf, X509V3_EXT_nconf_nid – functions to create X.509 certificate extensions based on OpenSSL configuration"
---

<p>X509V3_EXT_nconf, X509V3_EXT_nconf_nid – functions to create X.509 certificate extensions based on OpenSSL configuration</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 X509_EXTENSION *X509V3_EXT_nconf_nid(CONF *conf, X509V3_CTX *ctx, int ext_nid,
     const char *value);
 X509_EXTENSION *X509V3_EXT_nconf(CONF *conf, X509V3_CTX *ctx, const char *name,
     const char *value);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509V3_EXT_nconf_nid()</b> and <b>X509V3_EXT_nconf()</b> create a requested X.509 extension identified either by <i>name</i> or <i>ext_nid</i> correspondingly using <i>value</i> contains the string to encode.</p>
<p><i>conf</i> the configuration information where additional data will be read from. <i>conf</i> will typically come from a config file.</p>
<p>In case when <i>ctx</i> value is null, the default one is used.</p> <h2>NOTES</h2>
<p>Normally these functions should not be called directly. For many extensions they will not produce the expected results without a suitably configured context (<i>conf</i> and <i>ctx</i> arguments) that specifies the target object, issuer data etc.</p> <h2>RETURN VALUES</h2>
<p><b>X509V3_EXT_nconf()</b> and <b>X509V3_EXT_nconf_nid()</b> return an <b>X509_EXTENSION</b> object on success and NULL on failure.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

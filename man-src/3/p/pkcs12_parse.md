---
title: "PKCS12_parse(3)"
name: "pkcs12_parse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_parse/"
description: "PKCS12_parse – parse a PKCS#12 structure"
---

<p>PKCS12_parse – parse a PKCS#12 structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 int PKCS12_parse(PKCS12 *p12, const char *pass, EVP_PKEY **pkey, X509 **cert,
                  STACK_OF(X509) **ca);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_parse()</b> parses a PKCS12 structure.</p>
<p><b>p12</b> is the <b>PKCS12</b> structure to parse. <b>pass</b> is the passphrase to use. If successful the private key will be written to <b>*pkey</b>, the corresponding certificate to <b>*cert</b> and any additional certificates to <b>*ca</b>.</p> <h2>NOTES</h2>
<p>Each of the parameters <b>pkey</b>, <b>cert</b>, and <b>ca</b> can be NULL in which case the private key, the corresponding certificate, or the additional certificates, respectively, will be discarded. If any of <b>pkey</b> and <b>cert</b> is non-NULL the variable it points to is initialized. If <b>ca</b> is non-NULL and <b>*ca</b> is NULL a new STACK will be allocated. If <b>ca</b> is non-NULL and <b>*ca</b> is a valid STACK then additional certificates are appended in the given order to <b>*ca</b>.</p>
<p>The <b>friendlyName</b> and <b>localKeyID</b> attributes (if present) on each certificate will be stored in the <b>alias</b> and <b>keyid</b> attributes of the <b>X509</b> structure.</p>
<p>The parameter <b>pass</b> is interpreted as a string in the UTF-8 encoding. If it is not valid UTF-8, then it is assumed to be ISO8859-1 instead.</p>
<p>In particular, this means that passwords in the locale character set (or code page on Windows) must potentially be converted to UTF-8 before use. This may include passwords from local text files, or input from the terminal or command line. Refer to the documentation of <b>UI_OpenSSL</b>(3), for example.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_parse()</b> returns 1 for success and zero if an error occurred.</p>
<p>The error can be obtained from <b>ERR_get_error</b>(3)</p> <h2>BUGS</h2>
<p>Only a single private key and corresponding certificate is returned by this function. More complex PKCS#12 files with multiple private keys will only return the first match.</p>
<p>Only <b>friendlyName</b> and <b>localKeyID</b> attributes are currently stored in certificates. Other attributes are discarded.</p>
<p>Attributes currently cannot be stored in the private key <b>EVP_PKEY</b> structure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_PKCS12</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

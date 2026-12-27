---
title: "X509_check_ca(3)"
name: "x509_check_ca"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_check_ca/"
description: "X509_check_ca – check if given certificate is CA certificate"
---

<p>X509_check_ca – check if given certificate is CA certificate</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int X509_check_ca(const X509 *cert);</code></pre><h2>DESCRIPTION</h2>
<p>This function checks if given certificate is CA certificate (can be used to sign other certificates). The certificate must be a complete certificate otherwise an error is returned.</p> <h2>RETURN VALUES</h2>
<p>Function return 0, if it is not CA certificate, 1 if it is proper X509v3 CA certificate with <b>basicConstraints</b> extension CA:TRUE, 3, if it is self-signed X509 v1 certificate, 4, if it is certificate with <b>keyUsage</b> extension with bit <b>keyCertSign</b> set, but without <b>basicConstraints</b>, and 5 if it has outdated Netscape Certificate Type extension telling that it is CA certificate.</p>
<p>This function will also return 0 on error.</p>
<p>Actually, any nonzero value means that this certificate could have been used to sign other certificates.</p> <h2>SEE ALSO</h2>
<p><b>X509_verify_cert</b>(3), <b>X509_check_issued</b>(3), <b>X509_check_purpose</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

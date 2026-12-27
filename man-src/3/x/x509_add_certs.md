---
title: "X509_add_certs(3)"
name: "x509_add_certs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_add_certs/"
description: "X509_add_cert, X509_add_certs – X509 certificate list addition functions"
---

<p>X509_add_cert, X509_add_certs – X509 certificate list addition functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_add_cert(STACK_OF(X509) *sk, const X509 *cert, int flags);
 int X509_add_certs(STACK_OF(X509) *sk, const STACK_OF(X509) *certs, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_add_cert()</b> adds a certificate <i>cert</i> to the given list <i>sk</i>. It is an error for the <i>cert</i> argument to be NULL.</p>
<p><b>X509_add_certs()</b> adds a list of certificate <i>certs</i> to the given list <i>sk</i>. The <i>certs</i> argument may be NULL, which implies no effect. It does not modify the list <i>certs</i> but in case the <b>X509_ADD_FLAG_UP_REF</b> flag (described below) is set the reference counters of those of its members added to <i>sk</i> are increased.</p>
<p>Both these functions have a <i>flags</i> parameter, which is used to control details of the operation.</p>
<p>The value <b>X509_ADD_FLAG_DEFAULT</b>, which equals 0, means no special semantics.</p>
<p>If <b>X509_ADD_FLAG_UP_REF</b> is set then the reference counts of those certificates added successfully are increased.</p>
<p>If <b>X509_ADD_FLAG_PREPEND</b> is set then the certificates are prepended to <i>sk</i>. By default they are appended to <i>sk</i>. In both cases the original order of the added certificates is preserved.</p>
<p>If <b>X509_ADD_FLAG_NO_DUP</b> is set then certificates already contained in <i>sk</i>, which is determined using <b>X509_cmp</b>(3), are ignored.</p>
<p>If <b>X509_ADD_FLAG_NO_SS</b> is set then certificates that are marked self-signed, which is determined using <b>X509_self_signed</b>(3), are ignored.</p> <h2>RETURN VALUES</h2>
<p>Both functions return 1 for success and 0 for failure.</p> <h2>NOTES</h2>
<p>If <b>X509_add_certs()</b> is used with the flags <b>X509_ADD_FLAG_NO_DUP</b> or <b>X509_ADD_FLAG_NO_SS</b> it is advisable to use also <b>X509_ADD_FLAG_UP_REF</b> because otherwise likely not for all members of the <i>certs</i> list the ownership is transferred to the list of certificates <i>sk</i>.</p>
<p>Care should also be taken in case the <i>certs</i> argument equals <i>sk</i>.</p> <h2>SEE ALSO</h2>
<p><b>X509_cmp</b>(3) <b>X509_self_signed</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>X509_add_cert()</b> and <b>X509_add_certs()</b> were added in OpenSSL 3.0.</p>
<p><b>X509_add_cert()</b> had its cert parameter converted to be <i>const</i> in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

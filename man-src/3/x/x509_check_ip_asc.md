---
title: "X509_check_ip_asc(3)"
name: "x509_check_ip_asc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_check_ip_asc/"
description: "X509_check_host, X509_check_email, X509_check_ip, X509_check_ip_asc – X.509 certificate matching"
---

<p>X509_check_host, X509_check_email, X509_check_ip, X509_check_ip_asc – X.509 certificate matching</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int X509_check_host(const X509 *, const char *name, size_t namelen,
                     unsigned int flags, char **peername);
 int X509_check_email(const X509 *, const char *address, size_t addresslen,
                      unsigned int flags);
 int X509_check_ip(const X509 *, const unsigned char *address, size_t addresslen,
                   unsigned int flags);
 int X509_check_ip_asc(const X509 *, const char *address, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The certificate matching functions are used to check whether a certificate matches a given hostname, email address, or IP address. The validity of the certificate and its trust level has to be checked by other means.</p>
<p><b>X509_check_host()</b> checks if the certificate Subject Alternative Name (SAN) or Subject CommonName (CN) matches the specified hostname, which must be encoded in the preferred name syntax described in section 3.5 of RFC 1034. By default, wildcards are supported and they match only in the left-most label; but they may match part of that label with an explicit prefix or suffix. For example, by default, the host <b>name</b> &quot;www.example.com&quot; would match a certificate with a SAN or CN value of &quot;*.example.com&quot;, &quot;w*.example.com&quot; or &quot;*w.example.com&quot;.</p>
<p>Per section 6.4.2 of RFC 6125, <b>name</b> values representing international domain names must be given in A-label form. The <b>namelen</b> argument must be the number of characters in the name string or zero in which case the length is calculated with strlen(<b>name</b>). When <b>name</b> starts with a dot (e.g. &quot;.example.com&quot;), it will be matched by a certificate valid for any sub-domain of <b>name</b>, (see also <b>X509_CHECK_FLAG_SINGLE_LABEL_SUBDOMAINS</b> below).</p>
<p>When the certificate is matched, and <b>peername</b> is not NULL, a pointer to a copy of the matching SAN or CN from the peer certificate is stored at the address passed in <b>peername</b>. The application is responsible for freeing the peername via <b>OPENSSL_free()</b> when it is no longer needed.</p>
<p><b>X509_check_email()</b> checks if the certificate matches the specified email <b>address</b>. The mailbox syntax of RFC 822 is supported, comments are not allowed, and no attempt is made to normalize quoted characters. The mailbox syntax of RFC 6531 is supported for SmtpUTF8Mailbox address in subjectAltName according to RFC 8398, with similar limitations as for RFC 822 syntax, and no attempt is made to convert from A-label to U-label before comparison. The <b>addresslen</b> argument must be the number of characters in the address string or zero in which case the length is calculated with strlen(<b>address</b>).</p>
<p><b>X509_check_ip()</b> checks if the certificate matches a specified IPv4 or IPv6 address. The <b>address</b> array is in binary format, in network byte order. The length is either 4 (IPv4) or 16 (IPv6). Only explicitly marked addresses in the certificates are considered; IP addresses stored in DNS names and Common Names are ignored. There are currently no <b>flags</b> that would affect the behavior of this call.</p>
<p><b>X509_check_ip_asc()</b> is similar, except that the NUL-terminated string <b>address</b> is first converted to the internal representation.</p>
<p>The <b>flags</b> argument is usually 0. It can be the bitwise OR of the flags:</p>
<dl> 
<dt><b>X509_CHECK_FLAG_ALWAYS_CHECK_SUBJECT</b>,</dt> 
 
<dt><b>X509_CHECK_FLAG_NEVER_CHECK_SUBJECT</b>,</dt> 
 
<dt><b>X509_CHECK_FLAG_NO_WILDCARDS</b>,</dt> 
 
<dt><b>X509_CHECK_FLAG_NO_PARTIAL_WILDCARDS</b>,</dt> 
 
<dt><b>X509_CHECK_FLAG_MULTI_LABEL_WILDCARDS</b>.</dt> 
 
<dt><b>X509_CHECK_FLAG_SINGLE_LABEL_SUBDOMAINS</b>.</dt> 

</dl>
<p>The <b>X509_CHECK_FLAG_ALWAYS_CHECK_SUBJECT</b> flag causes the function to consider the subject DN even if the certificate contains at least one subject alternative name of the right type (DNS name or email address as appropriate); the default is to ignore the subject DN when at least one corresponding subject alternative names is present.</p>
<p>The <b>X509_CHECK_FLAG_NEVER_CHECK_SUBJECT</b> flag causes the function to never consider the subject DN even if the certificate contains no subject alternative names of the right type (DNS name or email address as appropriate); the default is to use the subject DN when no corresponding subject alternative names are present. If both <b>X509_CHECK_FLAG_ALWAYS_CHECK_SUBJECT</b> and <b>X509_CHECK_FLAG_NEVER_CHECK_SUBJECT</b> are specified, the latter takes precedence and the subject DN is not checked for matching names.</p>
<p>If set, <b>X509_CHECK_FLAG_NO_WILDCARDS</b> disables wildcard expansion; this only applies to <b>X509_check_host</b>.</p>
<p>If set, <b>X509_CHECK_FLAG_NO_PARTIAL_WILDCARDS</b> suppresses support for &quot;*&quot; as wildcard pattern in labels that have a prefix or suffix, such as: &quot;www*&quot; or &quot;*www&quot;; this only applies to <b>X509_check_host</b>.</p>
<p>If set, <b>X509_CHECK_FLAG_MULTI_LABEL_WILDCARDS</b> allows a &quot;*&quot; that constitutes the complete label of a DNS name (e.g. &quot;*.example.com&quot;) to match more than one label in <b>name</b>; this flag only applies to <b>X509_check_host</b>.</p>
<p>If set, <b>X509_CHECK_FLAG_SINGLE_LABEL_SUBDOMAINS</b> restricts <b>name</b> values which start with &quot;.&quot;, that would otherwise match any sub-domain in the peer certificate, to only match direct child sub-domains. Thus, for instance, with this flag set a <b>name</b> of &quot;.example.com&quot; would match a peer certificate with a DNS name of &quot;www.example.com&quot;, but would not match a peer certificate with a DNS name of &quot;www.sub.example.com&quot;; this flag only applies to <b>X509_check_host</b>.</p> <h2>RETURN VALUES</h2>
<p>The functions return 1 for a successful match, 0 for a failed match and -1 for an internal error: typically a memory allocation failure or an ASN.1 decoding error.</p>
<p>All functions can also return -2 if the input is malformed. For example, <b>X509_check_host()</b> returns -2 if the provided <b>name</b> contains embedded NULs.</p> <h2>NOTES</h2>
<p>Applications are encouraged to use <b>X509_VERIFY_PARAM_set1_host()</b> rather than explicitly calling <b>X509_check_host</b>(3). Hostname checks may be out of scope with the <b>DANE-EE</b>(3) certificate usage, and the internal checks will be suppressed as appropriate when DANE support is enabled.</p> <h2>SEE ALSO</h2>
<p><b>SSL_get_verify_result</b>(3), <b>X509_VERIFY_PARAM_set1_host</b>(3), <b>X509_VERIFY_PARAM_add1_host</b>(3), <b>X509_VERIFY_PARAM_set1_email</b>(3), <b>X509_VERIFY_PARAM_set1_ip</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

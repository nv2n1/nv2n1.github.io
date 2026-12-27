---
title: "SSL_set_hostflags(3)"
name: "ssl_set_hostflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_hostflags/"
description: "SSL_set1_dnsname, SSL_add1_dnsname, SSL_set1_ipaddr, SSL_add1_ipaddr, SSL_set1_host, SSL_add1_host, SSL_set_hostflags, SSL_get0_peername – SSL server verification parameters"
---

<p>SSL_set1_dnsname, SSL_add1_dnsname, SSL_set1_ipaddr, SSL_add1_ipaddr, SSL_set1_host, SSL_add1_host, SSL_set_hostflags, SSL_get0_peername – SSL server verification parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set1_host(SSL *s, const char *host);
 int SSL_add1_host(SSL *s, const char *host);
 int SSL_set1_dnsname(SSL *s, const char *dnsname);
 int SSL_add1_dnsname(SSL *s, const char *dnsname);
 int SSL_set1_ipaddr(SSL *s, const uint8_t *ip_asc);
 int SSL_add1_ipaddr(SSL *s, const char *ip_asc);
 void SSL_set_hostflags(SSL *s, unsigned int flags);
 const char *SSL_get0_peername(SSL *s);
 int SSL_set1_host(SSL *s, const char *host);
 int SSL_add1_host(SSL *s, const char *host);</code></pre><h2>DESCRIPTION</h2>
<p>These functions maintain lists of expected matches for peer certificate subject alternative name (SAN) values is peer certificates presented in an SSL connection. A peer certificate will be considered a match for validation purposes if all of the following are true:</p>
<p>* Any name in the dnsname list, if not empty, matches any SAN dnsname <br/> in the certificate. If verification flags allow it, these will also <br/> attempt to match against the CN in the subject.</p>
<p>* Any address in the IP address list, if not empty, matches any IP <br/> address SAN in the certificate.</p>
<p>The set1 family of functions clears the list, and sets the first value to the provided parameter if the provided parameter is not NULL.</p>
<p>The add1 family of functions adds a single entry to the list.</p>
<p><b>SSL_set1_dnsname()</b> clears the list of dnsnames to match certificate SAN dnsnames. If <i>dnsname</i> is not NULL, it will be checked for validity and added to the list of DNS name reference identifiers as its first entry.</p>
<p><b>SSL_set1_ipaddr()</b> clears the list of addresses to match certificate IP address SANs. If &lt;ip_asc&gt; is not NULL, it is parsed as an IPv4 or IPv6 address and added to the list as its first entry.</p>
<p><b>SSL_add1_dnsname()</b> adds <i>dnsname</i> to the list of DNS name reference identifiers, if it has the correct structure for a DNS name. This function is required for DANE TLSA in the presence of service name indirection via CNAME, MX or SRV records as specified in RFCs 7671, 7672, and 7673.</p>
<p><b>SSL_add1_ipaddr()</b> adds <i>ip_asc</i> to the list of IP addresses, if it parses as an IP address.</p>
<p>It is recommended that TLS clients use <b>SSL_set1_dnsname()</b> to configure server hostname validation and <b>SSL_set_tlsext_host_name</b>(3) to configure Server Name Indication (SNI), which may be crucial also for correct server certificate selection and/or routing of the connection request. <b>SSL_set1_ipaddr()</b> should be used for server IP address validation,</p>
<p><b>SSL_set_hostflags()</b> sets the <i>flags</i> that will be passed to <b>X509_check_host</b>(3) when name checks are applicable, by default the <i>flags</i> value is 0. See <b>X509_check_host</b>(3) for the list of available flags and their meaning.</p>
<p><b>SSL_get0_peername()</b> returns the DNS hostname or subject CommonName from the peer certificate that matched one of the reference identifiers. When wildcard matching is not disabled, the name matched in the peer certificate may be a wildcard name. When one of the reference identifiers configured via <b>SSL_set1_host()</b> or <b>SSL_add1_host()</b> starts with &quot;.&quot;, which indicates a parent domain prefix rather than a fixed name, the matched peer name may be a sub-domain of the reference identifier. The returned string is allocated by the library and is no longer valid once the associated <i>ssl</i> handle is cleared or freed, or a renegotiation takes place. Applications must not free the return value.</p>
<p>SSL clients are advised to use these functions in preference to explicitly calling <b>X509_check_host</b>(3). Hostname checks may be out of scope with the RFC 7671 <b>DANE-EE</b>(3) certificate usage, and the internal check will be suppressed as appropriate when DANE is enabled.</p> <h2>DEPRECATED FUNCTIONS</h2>
<p>SSL_set1_host and SSL_add1_host are deprecated as of OpenSSL 4.0.0. <b>SSL_set1_dnsname()</b>, <b>SSL_add1_dnsname()</b>, <b>SSL_set1_ipaddr()</b> and <b>SSL_add1_ipaddr()</b> should be used instead.</p>
<p><b>SSL_set1_host()</b> sets in the verification parameters of <i>s</i> the expected DNS hostname or IP address to <i>host</i>, clearing any previously specified IP address and hostnames. If <i>host</i> is NULL or the empty string, IP address and hostname checks are not performed on the peer certificate. When a nonempty <i>host</i> is specified, certificate verification automatically checks the peer hostname via <b>X509_check_host</b>(3) with <i>flags</i> as specified via <b>SSL_set_hostflags()</b>. Clients that enable DANE TLSA authentication via <b>SSL_dane_enable</b>(3) should leave it to that function to set the primary reference identifier of the peer, and should not call <b>SSL_set1_host()</b>.</p>
<p><b>SSL_add1_host()</b> adds <i>host</i> as an additional reference identifier that can match the peer's certificate. Any previous hostnames set via <b>SSL_set1_host()</b> or <b>SSL_add1_host()</b> are retained. Adding an IP address is allowed only if no IP address has been set before. No change is made if <i>host</i> is NULL or empty. The peer is considered verified when any of the added hostnames, if present, match, and the provided IP address, if present, matches.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set1_dnsname()</b>, <b>SSL_set1_ipaddr()</b>, <b>SSL_add1_dnsname()</b>, <b>SSL_add1_ipaddr()</b>, <b>SSL_set1_host()</b> and <b>SSL_add1_host()</b> return 1 for success and 0 for failure.</p>
<p><b>SSL_set_hostflags()</b> returns nothing at all.</p>
<p><b>SSL_get0_peername()</b> returns NULL if peername verification is not applicable (as with RFC 7671 <b>DANE-EE</b>(3)), or no trusted peername was matched. Otherwise, it returns the matched peername. To determine whether verification succeeded call <b>SSL_get_verify_result</b>(3).</p> <h2>EXAMPLES</h2>
<p>Suppose &quot;smtp.example.com&quot; is the MX host of the domain &quot;example.com&quot;. The calls below will arrange to match either the MX hostname or the destination domain name in the SMTP server certificate. Wildcards are supported, but must match the entire label. The actual name matched in the certificate (which might be a wildcard) is retrieved, and must be copied by the application if it is to be retained beyond the lifetime of the SSL connection.</p>

<pre> SSL_set_hostflags(ssl, X509_CHECK_FLAG_NO_PARTIAL_WILDCARDS);
 if (!SSL_set1_dnsname(ssl, &quot;smtp.example.com&quot;))
     /* error */
 if (!SSL_add1_dnsname(ssl, &quot;example.com&quot;))
     /* error */
 /* XXX: Perform SSL_connect() handshake and handle errors here */
 if (SSL_get_verify_result(ssl) == X509_V_OK) {
     const char *peername = SSL_get0_peername(ssl);
     if (peername != NULL)
         /* Name checks were in scope and matched the peername */
 }
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>X509_check_host</b>(3), <b>SSL_set_tlsext_host_name</b>(3), <b>SSL_get_verify_result</b>(3), <b>SSL_dane_enable</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p>
<p>SSL_set1_host and SSL_add1_host were deprecated in OpenSSL 4.0.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

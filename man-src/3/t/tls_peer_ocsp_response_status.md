---
title: "tls_peer_ocsp_response_status(3)"
name: "tls_peer_ocsp_response_status"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_peer_ocsp_response_status/"
description: "tls_peer_ocsp_response_status – inspect an OCSP response"
---

<p><code>tls_ocsp_process_response</code>, <code>tls_peer_ocsp_url</code>, <code>tls_peer_ocsp_response_status</code>, <code>tls_peer_ocsp_cert_status</code>, <code>tls_peer_ocsp_crl_reason</code>, <code>tls_peer_ocsp_result</code>, <code>tls_peer_ocsp_revocation_time</code>, <code>tls_peer_ocsp_this_update</code>, <code>tls_peer_ocsp_next_update</code> – inspect an OCSP response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_ocsp_process_response(struct tls *ctx, const unsigned char *response, size_t size);
const char *
tls_peer_ocsp_url(struct tls *ctx);
int
tls_peer_ocsp_response_status(struct tls *ctx);
int
tls_peer_ocsp_cert_status(struct tls *ctx);
int
tls_peer_ocsp_crl_reason(struct tls *ctx);
const char *
tls_peer_ocsp_result(struct tls *ctx);
time_t
tls_peer_ocsp_revocation_time(struct tls *ctx);
time_t
tls_peer_ocsp_this_update(struct tls *ctx);
time_t
tls_peer_ocsp_next_update(struct tls *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><code>tls_ocsp_process_response</code>() processes a raw OCSP response in <var>response</var> of size <var>size</var> to check the revocation status of the peer certificate from <var>ctx</var>. A successful return code of 0 indicates that the certificate has not been revoked.</p>
<p><code>tls_peer_ocsp_url</code>() returns the URL for OCSP validation of the peer certificate from <var>ctx</var>.</p>
<p>The following functions return information about the peer certificate from <var>ctx</var> that was obtained by validating a stapled OCSP response during the handshake, or via a previous call to <code>tls_ocsp_process_response</code>().</p>
<p><code>tls_peer_ocsp_response_status</code>() returns the OCSP response status as per RFC 6960 section 2.3.</p>
<p><code>tls_peer_ocsp_cert_status</code>() returns the OCSP certificate status code as per RFC 6960 section 2.2.</p>
<p><code>tls_peer_ocsp_crl_reason</code>() returns the OCSP certificate revocation reason status code as per RFC 5280 section 5.3.1.</p>
<p><code>tls_peer_ocsp_result</code>() returns a textual representation of the OCSP status code returned by one of the previous three functions. If the OCSP response was valid and the certificate was not revoked, the string indicates the OCSP certificate status. Otherwise, the string indicates the OCSP certificate revocation reason or the OCSP error.</p>
<p><code>tls_peer_ocsp_revocation_time</code>() returns the OCSP revocation time.</p>
<p><code>tls_peer_ocsp_this_update</code>() returns the OCSP this update time.</p>
<p><code>tls_peer_ocsp_next_update</code>() returns the OCSP next update time.</p> <h2>RETURN VALUES</h2>
<p><code>tls_ocsp_process_response</code>() returns 0 on success or -1 on error.</p>
<p><code>tls_peer_ocsp_url</code>() and <code>tls_peer_ocsp_result</code>() return <code>NULL</code> on error or an out of memory condition.</p>
<p>The <code>tls_peer_ocsp_response_status</code>() function returns one of <code>TLS_OCSP_RESPONSE_SUCCESSFUL</code>, <code>TLS_OCSP_RESPONSE_MALFORMED</code>, <code>TLS_OCSP_RESPONSE_INTERNALERROR</code>, <code>TLS_OCSP_RESPONSE_TRYLATER</code>, <code>TLS_OCSP_RESPONSE_SIGREQUIRED</code>, or <code>TLS_OCSP_RESPONSE_UNAUTHORIZED</code> on success or -1 on error.</p>
<p>The <code>tls_peer_ocsp_cert_status</code>() function returns one of <code>TLS_OCSP_CERT_GOOD</code>, <code>TLS_OCSP_CERT_REVOKED</code>, or <code>TLS_OCSP_CERT_UNKNOWN</code> on success, and -1 on error.</p>
<p>The <code>tls_peer_ocsp_crl_reason</code>() function returns one of <code>TLS_CRL_REASON_UNSPECIFIED</code>, <code>TLS_CRL_REASON_KEY_COMPROMISE</code>, <code>TLS_CRL_REASON_CA_COMPROMISE</code>, <code>TLS_CRL_REASON_AFFILIATION_CHANGED</code>, <code>TLS_CRL_REASON_SUPERSEDED</code>, <code>TLS_CRL_REASON_CESSATION_OF_OPERATION</code>, <code>TLS_CRL_REASON_CERTIFICATE_HOLD</code>, <code>TLS_CRL_REASON_REMOVE_FROM_CRL</code>, <code>TLS_CRL_REASON_PRIVILEGE_WITHDRAWN</code>, or <code>TLS_CRL_REASON_AA_COMPROMISE</code> on success or -1 on error.</p>
<p><code>tls_peer_ocsp_revocation_time</code>(), <code>tls_peer_ocsp_this_update</code>(), and <code>tls_peer_ocsp_next_update</code>() return a time in epoch-seconds on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_client(3), tls_config_ocsp_require_stapling(3), tls_conn_version(3), tls_connect(3), tls_handshake(3), tls_init(3)</p> <h2>HISTORY</h2>
<p>These functions appeared in OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>Bob Beck &lt;<a href="mailto:beck@openbsd.org">beck@openbsd.org</a>&gt; <br/> Marko Kreen &lt;<a href="mailto:markokr@gmail.com">markokr@gmail.com</a>&gt;</p>

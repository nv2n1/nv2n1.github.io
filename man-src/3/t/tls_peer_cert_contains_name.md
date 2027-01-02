---
title: "tls_peer_cert_contains_name(3)"
name: "tls_peer_cert_contains_name"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_peer_cert_contains_name/"
description: "tls_peer_cert_contains_name – inspect an established TLS connection"
---

<p><code>tls_conn_version</code>, <code>tls_conn_cipher</code>, <code>tls_conn_cipher_strength</code>, <code>tls_conn_alpn_selected</code>, <code>tls_conn_servername</code>, <code>tls_conn_session_resumed</code>, <code>tls_peer_cert_provided</code>, <code>tls_peer_cert_contains_name</code>, <code>tls_peer_cert_chain_pem</code>, <code>tls_peer_cert_issuer</code>, <code>tls_peer_cert_subject</code>, <code>tls_peer_cert_hash</code>, <code>tls_peer_cert_notbefore</code>, <code>tls_peer_cert_notafter</code> – inspect an established TLS connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
const char *
tls_conn_version(struct tls *ctx);
const char *
tls_conn_cipher(struct tls *ctx);
int
tls_conn_cipher_strength(struct tls *ctx);
const char *
tls_conn_alpn_selected(struct tls *ctx);
const char *
tls_conn_servername(struct tls *ctx);
int
tls_conn_session_resumed(struct tls *ctx);
int
tls_peer_cert_provided(struct tls *ctx);
int
tls_peer_cert_contains_name(struct tls *ctx, const char *name);
const uint8_t *
tls_peer_cert_chain_pem(struct tls *ctx, size_t *size);
const char *
tls_peer_cert_issuer(struct tls *ctx);
const char *
tls_peer_cert_subject(struct tls *ctx);
const char *
tls_peer_cert_hash(struct tls *ctx);
time_t
tls_peer_cert_notbefore(struct tls *ctx);
time_t
tls_peer_cert_notafter(struct tls *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return information about a TLS connection and will only succeed after the handshake is complete (the connection information applies to both clients and servers, unless noted otherwise):</p>
<p><code>tls_conn_version</code>() returns a string corresponding to a TLS version negotiated with the peer connected to <var>ctx</var>.</p>
<p><code>tls_conn_cipher</code>() returns a string corresponding to the cipher suite negotiated with the peer connected to <var>ctx</var>.</p>
<p><code>tls_conn_cipher_strength</code>() returns the strength in bits for the symmetric cipher that is being used with the peer connected to <var>ctx</var>.</p>
<p><code>tls_conn_alpn_selected</code>() returns a string that specifies the ALPN protocol selected for use with the peer connected to <var>ctx</var>. If no protocol was selected then NULL is returned.</p>
<p><code>tls_conn_servername</code>() returns a string corresponding to the servername that the client connected to <var>ctx</var> requested by sending a TLS Server Name Indication extension (server only).</p>
<p><code>tls_conn_session_resumed</code>() indicates whether a TLS session has been resumed during the handshake with the server connected to <var>ctx</var> (client only).</p>
<p><code>tls_peer_cert_provided</code>() checks if the peer of <var>ctx</var> has provided a certificate.</p>
<p><code>tls_peer_cert_contains_name</code>() checks if the peer of a TLS <var>ctx</var> has provided a certificate that contains a SAN or CN that matches <var>name</var>.</p>
<p><code>tls_peer_cert_chain_pem</code>() returns a pointer to memory containing a PEM-encoded certificate chain for the peer certificate from <var>ctx</var>.</p>
<p><code>tls_peer_cert_subject</code>() returns a string corresponding to the subject of the peer certificate from <var>ctx</var>.</p>
<p><code>tls_peer_cert_issuer</code>() returns a string corresponding to the issuer of the peer certificate from <var>ctx</var>.</p>
<p><code>tls_peer_cert_hash</code>() returns a string corresponding to a hash of the raw peer certificate from <var>ctx</var> prefixed by a hash name followed by a colon. The hash currently used is SHA256, though this could change in the future. The hash string for a certificate in file <var>mycert.crt</var> can be generated using the commands:</p> <pre>h=$(openssl x509 -outform der -in mycert.crt | sha256)
printf &quot;SHA256:${h}\n&quot;</pre> <p><code>tls_peer_cert_notbefore</code>() returns the time corresponding to the start of the validity period of the peer certificate from <var>ctx</var>.</p>
<p><code>tls_peer_cert_notafter</code>() returns the time corresponding to the end of the validity period of the peer certificate from <var>ctx</var>.</p> <h2>RETURN VALUES</h2>
<p>The <code>tls_conn_session_resumed</code>() function returns 1 if a TLS session was resumed or 0 if it was not.</p>
<p>The <code>tls_peer_cert_provided</code>() and <code>tls_peer_cert_contains_name</code>() functions return 1 if the check succeeds or 0 if it does not.</p>
<p><code>tls_peer_cert_notbefore</code>() and <code>tls_peer_cert_notafter</code>() return a time in epoch-seconds on success or -1 on error.</p>
<p>The functions that return a pointer return <code>NULL</code> on error or an out of memory condition.</p> <h2>SEE ALSO</h2>
<p>tls_configure(3), tls_handshake(3), tls_init(3), tls_ocsp_process_response(3)</p> <h2>HISTORY</h2>
<p><code>tls_conn_version</code>(), <code>tls_conn_cipher</code>(), <code>tls_peer_cert_provided</code>(), <code>tls_peer_cert_contains_name</code>(), <code>tls_peer_cert_issuer</code>(), <code>tls_peer_cert_subject</code>(), <code>tls_peer_cert_hash</code>(), <code>tls_peer_cert_notbefore</code>(), and <code>tls_peer_cert_notafter</code>() appeared in OpenBSD 5.9.</p>
<p><code>tls_conn_servername</code>() and <code>tls_conn_alpn_selected</code>() appeared in OpenBSD 6.1.</p>
<p><code>tls_conn_session_resumed</code>() appeared in OpenBSD 6.3.</p>
<p><code>tls_conn_cipher_strength</code>() appeared in OpenBSD 6.7.</p> <h2>AUTHORS</h2>
<p>Bob Beck &lt;<a href="mailto:beck@openbsd.org">beck@openbsd.org</a>&gt; <br/> Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt;</p>

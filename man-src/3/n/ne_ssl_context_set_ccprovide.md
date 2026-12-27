---
title: "ne_ssl_context_set_ccprovide(3)"
name: "ne_ssl_context_set_ccprovide"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_context_set_ccprovide/"
description: "ne_ssl_context_create, ne_ssl_context_trustcert, ne_ssl_context_trustdefca, ne_ssl_context_keypair, ne_ssl_context_set_clicert, ne_ssl_context_set_ccprovide, ne_ssl_context_set_versions, ne_ssl_context_set_verify, ne_ssl_context_set_flag, ne_ssl_context_get_flag, ne_ssl_context_destroy – SSL context management functions"
---

<p>ne_ssl_context_create, ne_ssl_context_trustcert, ne_ssl_context_trustdefca, ne_ssl_context_keypair, ne_ssl_context_set_clicert, ne_ssl_context_set_ccprovide, ne_ssl_context_set_versions, ne_ssl_context_set_verify, ne_ssl_context_set_flag, ne_ssl_context_get_flag, ne_ssl_context_destroy - SSL context management functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
ne_ssl_context *ne_ssl_context_create(int mode);
void ne_ssl_context_trustcert(ne_ssl_context *ctx, const ne_ssl_certificate *cert);
void ne_ssl_context_trustdefca(ne_ssl_context *ctx);
int ne_ssl_context_keypair(ne_ssl_context *ctx, const char *cert, const char *key);
void ne_ssl_context_set_clicert(ne_ssl_context *ctx, const ne_ssl_client_cert *cc);
void ne_ssl_context_set_ccprovide(ne_ssl_context *ctx, ne_ssl_ccprovide_fn provider, void *userdata);
int ne_ssl_context_set_versions(ne_ssl_context *ctx, enum ne_ssl_protocol min, enum ne_ssl_protocol max);
int ne_ssl_context_set_verify(ne_ssl_context *ctx, int required, const char *ca_names, const char *verify_cas);
void ne_ssl_context_set_flag(ne_ssl_context *ctx, int flag, int value);
int ne_ssl_context_get_flag(ne_ssl_context *ctx, int flag);
void ne_ssl_context_destroy(ne_ssl_context *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_context_create</b> function creates an SSL context object. The <i>mode</i> parameter should be <b>NE_SSL_CTX_CLIENT</b> for a client context, <b>NE_SSL_CTX_SERVER</b> for a server context.</p>
<p>For a client context, the <b>ne_ssl_context_trustcert</b> function configures the context to trust the certificate <i>cert</i>. The <b>ne_ssl_context_trustdefca</b> function configures the context to trust the default system certificate authorities.</p>
<p>For a server context, the <b>ne_ssl_context_keypair</b> function configures the server certificate and private key. The <i>cert</i> and <i>key</i> parameters are filenames to PEM-encoded certificates.</p>
<p>The <b>ne_ssl_context_set_clicert</b> function configures a client certificate for a client context. The client certificate <i>cc</i> must be in the decrypted state. The certificate object is duplicated internally and may be destroyed by the caller after the function returns.</p>
<p>The <b>ne_ssl_context_set_ccprovide</b> function registers a callback to provide a client certificate on demand if requested by the server. The <i>provider</i> callback is passed the <i>userdata</i> pointer, an array of acceptable CA distinguished names, and the count of names in the array.</p>
<p>The <b>ne_ssl_context_set_versions</b> function sets the minimum and maximum SSL/TLS protocol versions allowed for the connection. This must be called before initiating the SSL handshake.</p>
<p>For a server context, the <b>ne_ssl_context_set_verify</b> function configures client certificate verification. If <i>required</i> is non-zero, a client certificate is required. If <i>ca_names</i> is non-NULL, it specifies a filename containing PEM certificates from which CA names are sent in the client certificate request. The <i>verify_cas</i> parameter specifies CAs used for verification.</p>
<p>The <b>ne_ssl_context_set_flag</b> function sets a flag for the SSL context. The <b>ne_ssl_context_get_flag</b> function retrieves the current value of a flag. No flags are currently defined.</p>
<p>The <b>ne_ssl_context_destroy</b> function destroys an SSL context object and frees all associated resources.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_context_create</b> returns an SSL context object, or NULL on error.</p>
<p><b>ne_ssl_context_keypair</b>, <b>ne_ssl_context_set_versions</b>, and <b>ne_ssl_context_set_verify</b> return zero on success, or non-zero on error.</p>
<p><b>ne_ssl_context_get_flag</b> returns the flag value.</p> <h2>HISTORY</h2>
<p><b>ne_ssl_context_set_clicert</b> and <b>ne_ssl_context_trustdefca</b> are available in neon 0.37.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>ne_sock_handshake</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>

---
title: "ne_ssl_clicert_encrypted(3)"
name: "ne_ssl_clicert_encrypted"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_clicert_encrypted/"
description: "ne_ssl_clicert_read, ne_ssl_clicert_import, ne_ssl_clicert_fromuri, ne_ssl_clicert_name, ne_ssl_clicert_encrypted, ne_ssl_clicert_decrypt, ne_ssl_clicert_owner, ne_ssl_clicert_free – SSL client certificate handling"
---

<p>ne_ssl_clicert_read, ne_ssl_clicert_import, ne_ssl_clicert_fromuri, ne_ssl_clicert_name, ne_ssl_clicert_encrypted, ne_ssl_clicert_decrypt, ne_ssl_clicert_owner, ne_ssl_clicert_free – SSL client certificate handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
ne_ssl_client_cert *ne_ssl_clicert_read(const char *filename);
ne_ssl_client_cert *ne_ssl_clicert_import(const unsigned char *filename, size_t buflen);
ne_ssl_client_cert *ne_ssl_clicert_fromuri(const char *uri, unsigned flags);
const char *ne_ssl_clicert_name(const ne_ssl_client_cert *ccert);
int ne_ssl_clicert_encrypted(const ne_ssl_client_cert *ccert);
int ne_ssl_clicert_decrypt(ne_ssl_client_cert *ccert, const char *password);
const ne_ssl_certificate *ne_ssl_clicert_owner(const ne_ssl_client_cert *ccert);
void ne_ssl_clicert_free(ne_ssl_client_cert *ccert);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_clicert_read</b> function reads a client certificate from a PKCS#12-formatted file, and returns an <b>ne_ssl_client_cert</b> object. The <b>ne_ssl_clicert_import</b> function reads a client certificate from a memory buffer using the PKCS#12 format. The <b>ne_ssl_clicert_fromuri</b> function loads a client certificate from a URI. URI schemes supported are defined by the SSL/TLS toolkit, and may include <b>PKCS#11 URIs</b>[1].</p>
<p>A <b>ne_ssl_client_cert</b> object represents both a client certificate and the associated private key; the term &quot;client certificate&quot; is used here to refer to this pair. A client certificate object loaded by any of the above functions can be in one of two states: <i>encrypted</i> or <i>decrypted</i>. The <b>ne_ssl_clicert_encrypted</b> function will return non-zero if the client certificate is in the <i>encrypted</i> state.</p>
<p>A client certificate <i>must</i> be in the decrypted state before it is associated with a session. <b>ne_ssl_clicert_decrypt</b> can be used to decrypt a client certificate using the appropriate password. This function must only be called if the object is in the <i>encrypted</i> state; if decryption fails, the certificate state does not change, so decryption can be attempted more than once using different passwords.</p>
<p>A client certificate can be given a &quot;friendly name&quot; when it is created; <b>ne_ssl_clicert_name</b> will return this name (or NULL if no friendly name was specified). <b>ne_ssl_clicert_name</b> can be used when the client certificate is in either the encrypted or decrypted state, and will return the same string for the lifetime of the object.</p>
<p>The function <b>ne_ssl_clicert_owner</b> returns the certificate part of the client certificate; it must only be called if the client certificate is in the <i>decrypted</i> state.</p>
<p>When the client certificate object is no longer needed, the <b>ne_ssl_clicert_free</b> function should be used to destroy the object.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_clicert_read</b>, <b>ne_ssl_clicert_import</b> and <b>ne_ssl_clicert_fromuri</b> all return a client certificate object, or NULL if the certificate could not be read/imported. <b>ne_ssl_clicert_encrypted</b> returns zero if the object is in the decrypted state, or non-zero if it is in the encrypted state. <b>ne_ssl_clicert_name</b> returns a NUL-terminated friendly name string, or NULL. <b>ne_ssl_clicert_owner</b> returns a certificate object.</p> <h2>EXAMPLES</h2>
<p>The following code reads a client certificate and decrypts it if necessary, then loads it into an HTTP session.</p>
 <pre>ne_ssl_client_cert *ccert;
ccert = ne_ssl_clicert_read(&quot;/path/to/client.p12&quot;);
if (ccert == NULL) {
   /* handle error... */
} else if (ne_ssl_clicert_encrypted(ccert)) {
   char *password = prompt_for_password();
   if (ne_ssl_clicert_decrypt(ccert, password)) {
      /* could not decrypt! handle error... */
   }
}
ne_ssl_set_clicert(sess, ccert);</pre> <h2>HISTORY</h2>
<p><b>ne_ssl_clicert_import</b> was added in neon 0.30.0. <b>ne_ssl_clicert_fromuri</b> was added in neon 0.35.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_ssl_cert_read/">ne_ssl_cert_read</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>PKCS#11 URIs</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc7512.html</p>

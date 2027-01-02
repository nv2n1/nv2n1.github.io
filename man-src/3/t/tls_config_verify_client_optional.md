---
title: "tls_config_verify_client_optional(3)"
name: "tls_config_verify_client_optional"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_verify_client_optional/"
description: "tls_config_verify_client_optional – TLS certificate and key configuration"
---

<p><code>tls_load_file</code>, <code>tls_unload_file</code>, <code>tls_config_set_ca_file</code>, <code>tls_config_set_ca_path</code>, <code>tls_config_set_ca_mem</code>, <code>tls_config_set_cert_file</code>, <code>tls_config_set_cert_mem</code>, <code>tls_config_set_crl_file</code>, <code>tls_config_set_crl_mem</code>, <code>tls_config_set_key_file</code>, <code>tls_config_set_key_mem</code>, <code>tls_config_set_ocsp_staple_mem</code>, <code>tls_config_set_ocsp_staple_file</code>, <code>tls_config_set_keypair_file</code>, <code>tls_config_set_keypair_mem</code>, <code>tls_config_set_keypair_ocsp_file</code>, <code>tls_config_set_keypair_ocsp_mem</code>, <code>tls_config_add_keypair_file</code>, <code>tls_config_add_keypair_ocsp_mem</code>, <code>tls_config_add_keypair_ocsp_file</code>, <code>tls_config_add_keypair_mem</code>, <code>tls_config_clear_keys</code>, <code>tls_config_set_verify_depth</code>, <code>tls_config_verify_client</code>, <code>tls_config_verify_client_optional</code>, <code>tls_default_ca_cert_file</code> – TLS certificate and key configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
uint8_t *
tls_load_file(const char *file, size_t *len, char *password);
void
tls_unload_file(uint8_t *buf, size_t len);
int
tls_config_set_ca_file(struct tls_config *config, const char *ca_file);
int
tls_config_set_ca_path(struct tls_config *config, const char *ca_path);
int
tls_config_set_ca_mem(struct tls_config *config, const uint8_t *cert, size_t len);
int
tls_config_set_cert_file(struct tls_config *config, const char *cert_file);
int
tls_config_set_cert_mem(struct tls_config *config, const uint8_t *cert, size_t len);
int
tls_config_set_crl_file(struct tls_config *config, const char *crl_file);
int
tls_config_set_crl_mem(struct tls_config *config, const uint8_t *crl, size_t len);
int
tls_config_set_key_file(struct tls_config *config, const char *key_file);
int
tls_config_set_key_mem(struct tls_config *config, const uint8_t *key, size_t len);
int
tls_config_set_ocsp_staple_mem(struct tls_config *config, const uint8_t *staple, size_t len);
int
tls_config_set_ocsp_staple_file(struct tls_config *config, const char *staple_file);
int
tls_config_set_keypair_file(struct tls_config *config, const char *cert_file, const char *key_file);
int
tls_config_set_keypair_mem(struct tls_config *config, const uint8_t *cert, size_t cert_len, const uint8_t *key, size_t key_len);
int
tls_config_set_keypair_ocsp_file(struct tls_config *config, const char *cert_file, const char *key_file, const char *staple_file);
int
tls_config_set_keypair_ocsp_mem(struct tls_config *config, const uint8_t *cert, size_t cert_len, const uint8_t *key, size_t key_len, const uint8_t *staple, size_t staple_len);
int
tls_config_add_keypair_file(struct tls_config *config, const char *cert_file, const char *key_file);
int
tls_config_add_keypair_mem(struct tls_config *config, const uint8_t *cert, size_t cert_len, const uint8_t *key, size_t key_len);
int
tls_config_add_keypair_ocsp_file(struct tls_config *config, const char *cert_file, const char *key_file, const char *staple_file);
int
tls_config_add_keypair_ocsp_mem(struct tls_config *config, const uint8_t *cert, size_t cert_len, const uint8_t *key, size_t key_len, const uint8_t *staple, size_t staple_len);
void
tls_config_clear_keys(struct tls_config *config);
int
tls_config_set_verify_depth(struct tls_config *config, int verify_depth);
void
tls_config_verify_client(struct tls_config *config);
void
tls_config_verify_client_optional(struct tls_config *config);
const char *
tls_default_ca_cert_file(void);</code></pre><h2>DESCRIPTION</h2>
<p><code>tls_load_file</code>() loads a certificate or key from disk into memory to be used with <code>tls_config_set_ca_mem</code>(), <code>tls_config_set_cert_mem</code>(), <code>tls_config_set_crl_mem</code>() or <code>tls_config_set_key_mem</code>(). A private key will be decrypted if the optional <var>password</var> argument is specified.</p>
<p><code>tls_unload_file</code>() unloads the memory that was returned from an earlier <code>tls_load_file</code>() call, ensuring that the memory contents is discarded.</p>
<p><code>tls_default_ca_cert_file</code>() returns the path of the file that contains the default root certificates.</p>
<p><code>tls_config_set_ca_file</code>() loads a file containing the root certificates.</p>
<p><code>tls_config_set_ca_path</code>() sets the path (directory) which should be searched for root certificates.</p>
<p><code>tls_config_set_ca_mem</code>() sets the root certificates directly from memory.</p>
<p><code>tls_config_set_cert_file</code>() loads a file containing the public certificate.</p>
<p><code>tls_config_set_cert_mem</code>() sets the public certificate directly from memory.</p>
<p><code>tls_config_set_crl_file</code>() loads a file containing the Certificate Revocation List (CRL).</p>
<p><code>tls_config_set_crl_mem</code>() sets the CRL directly from memory.</p>
<p><code>tls_config_set_key_file</code>() loads a file containing the private key.</p>
<p><code>tls_config_set_key_mem</code>() directly sets the private key from memory.</p>
<p><code>tls_config_set_ocsp_staple_file</code>() loads a file containing a DER-encoded OCSP response to be stapled during the TLS handshake.</p>
<p><code>tls_config_set_ocsp_staple_mem</code>() sets a DER-encoded OCSP response to be stapled during the TLS handshake from memory.</p>
<p><code>tls_config_set_keypair_file</code>() loads two files from which the public certificate and private key will be read.</p>
<p><code>tls_config_set_keypair_mem</code>() directly sets the public certificate and private key from memory.</p>
<p><code>tls_config_set_keypair_ocsp_file</code>() loads three files containing the public certificate, private key, and DER-encoded OCSP staple.</p>
<p><code>tls_config_set_keypair_ocsp_mem</code>() directly sets the public certificate, private key, and DER-encoded OCSP staple from memory.</p>
<p><code>tls_config_add_keypair_file</code>() adds an additional public certificate and private key from the specified files, used as an alternative certificate for Server Name Indication (server only).</p>
<p><code>tls_config_add_keypair_mem</code>() adds an additional public certificate and private key from memory, used as an alternative certificate for Server Name Indication (server only).</p>
<p><code>tls_config_add_keypair_ocsp_file</code>() adds an additional public certificate, private key, and DER-encoded OCSP staple from the specified files, used as an alternative certificate for Server Name Indication (server only).</p>
<p><code>tls_config_add_keypair_ocsp_mem</code>() adds an additional public certificate, private key, and DER-encoded OCSP staple from memory, used as an alternative certificate for Server Name Indication (server only).</p>
<p><code>tls_config_clear_keys</code>() clears any secret keys from memory.</p>
<p><code>tls_config_set_verify_depth</code>() limits the number of intermediate certificates that will be followed during certificate validation.</p>
<p><code>tls_config_verify_client</code>() enables client certificate verification, requiring the client to send a certificate (server only).</p>
<p><code>tls_config_verify_client_optional</code>() enables client certificate verification, without requiring the client to send a certificate (server only).</p> <h2>RETURN VALUES</h2>
<p><code>tls_load_file</code>() returns <code>NULL</code> on error or an out of memory condition.</p>
<p>The other functions return 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_config_ocsp_require_stapling(3), tls_config_set_protocols(3), tls_config_set_session_id(3), tls_configure(3), tls_init(3)</p> <h2>HISTORY</h2>
<p><code>tls_config_set_ca_file</code>(), <code>tls_config_set_ca_path</code>(), <code>tls_config_set_cert_file</code>(), <code>tls_config_set_cert_mem</code>(), <code>tls_config_set_key_file</code>(), <code>tls_config_set_key_mem</code>(), and <code>tls_config_set_verify_depth</code>() appeared in OpenBSD 5.6 and got their final names in OpenBSD 5.7.</p>
<p><code>tls_load_file</code>(), <code>tls_config_set_ca_mem</code>(), and <code>tls_config_clear_keys</code>() appeared in OpenBSD 5.7.</p>
<p><code>tls_config_verify_client</code>() and <code>tls_config_verify_client_optional</code>() appeared in OpenBSD 5.9.</p>
<p><code>tls_config_set_keypair_file</code>() and <code>tls_config_set_keypair_mem</code>() appeared in OpenBSD 6.0, and <code>tls_config_add_keypair_file</code>() and <code>tls_config_add_keypair_mem</code>() in OpenBSD 6.1.</p>
<p><code>tls_config_set_crl_file</code>() and <code>tls_config_set_crl_mem</code>() appeared in OpenBSD 6.2.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; with contributions from <br/> Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt; and <br/> Bob Beck &lt;<a href="mailto:beck@openbsd.org">beck@openbsd.org</a>&gt;.</p>
<p><code>tls_load_file</code>() and <code>tls_config_set_ca_mem</code>() were written by <br/> Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt;.</p>

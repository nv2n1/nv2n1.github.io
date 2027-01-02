---
title: "tls_config_set_session_lifetime(3)"
name: "tls_config_set_session_lifetime"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_set_session_lifetime/"
description: "tls_config_set_session_fd, tls_config_set_session_id, tls_config_set_session_lifetime, tls_config_add_ticket_key – configure resuming of TLS handshakes"
---

<p><code>tls_config_set_session_fd</code>, <code>tls_config_set_session_id</code>, <code>tls_config_set_session_lifetime</code>, <code>tls_config_add_ticket_key</code> – configure resuming of TLS handshakes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_config_set_session_fd(struct tls_config *config, int session_fd);
int
tls_config_set_session_id(struct tls_config *config, const unsigned char *session_id, size_t len);
int
tls_config_set_session_lifetime(struct tls_config *config, int lifetime);
int
tls_config_add_ticket_key(struct tls_config *config, uint32_t keyrev, unsigned char *key, size_t keylen);</code></pre><h2>DESCRIPTION</h2>
<p><code>tls_config_set_session_fd</code>() sets a file descriptor to be used to manage data for TLS sessions (client only). The given file descriptor must be a regular file and be owned by the current user, with permissions being restricted to only allow the owner to read and write the file (0600). If the file has a non-zero length, the client will attempt to read session data from this file and resume the previous TLS session with the server. Upon a successful handshake the file will be updated with current session data, if available. The caller is responsible for closing this file descriptor, after all TLS contexts that have been configured to use it have been freed via <code>tls_free</code>().</p>
<p><code>tls_config_set_session_id</code>() sets the session identifier that will be used by the TLS server when sessions are enabled (server only). By default a random value is used.</p>
<p><code>tls_config_set_session_lifetime</code>() sets the lifetime to be used for TLS sessions (server only). Session support is disabled if a lifetime of zero is specified, which is the default.</p>
<p><code>tls_config_add_ticket_key</code>() adds a key used for the encryption and authentication of TLS tickets (server only). By default keys are generated and rotated automatically based on their lifetime. This function should only be used to synchronise ticket encryption key across multiple processes. Re-adding a known key will result in an error, unless it is the most recently added key.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_accept_socket(3), tls_config_set_protocols(3), tls_init(3), tls_load_file(3), tls_server(3)</p> <h2>HISTORY</h2>
<p><code>tls_config_set_session_id</code>(), <code>tls_config_set_session_lifetime</code>() and <code>tls_config_add_ticket_key</code>() appeared in OpenBSD 6.1.</p>
<p><code>tls_config_set_session_fd</code>() appeared in OpenBSD 6.3.</p> <h2>AUTHORS</h2>
<p>Claudio Jeker &lt;<a href="mailto:claudio@openbsd.org">claudio@openbsd.org</a>&gt; <br/> Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt;</p>

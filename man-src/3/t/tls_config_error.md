---
title: "tls_config_error(3)"
name: "tls_config_error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_error/"
description: "tls_init, tls_config_new, tls_config_free, tls_config_error – initialize TLS client and server API"
---

<p><code>tls_init</code>, <code>tls_config_new</code>, <code>tls_config_free</code>, <code>tls_config_error</code> – initialize TLS client and server API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_init(void);
struct tls_config *
tls_config_new(void);
void
tls_config_free(struct tls_config *config);
const char *
tls_config_error(struct tls_config *config);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tls</code> family of functions establishes a secure communications channel using the TLS socket protocol. Both clients and servers are supported.</p>
<p>The <code>tls_init</code>() function initializes global data structures. It is no longer necessary to call this function directly, since it is invoked internally when needed. It may be called more than once, and may be called concurrently.</p>
<p>Before a connection is created, a configuration must be created. The <code>tls_config_new</code>() function allocates, initializes, and returns a new default configuration object that can be used for future connections. Several functions exist to change the options of the configuration; see tls_config_set_protocols(3), tls_load_file(3), tls_config_ocsp_require_stapling(3), and tls_config_verify(3).</p>
<p>The <code>tls_config_error</code>() function may be used to retrieve a string containing more information about the most recent error relating to a configuration.</p>
<p>A TLS connection object is created by tls_client(3) or tls_server(3) and configured with tls_configure(3).</p>
<p>A client connection is initiated after configuration by calling tls_connect(3). A server can accept a new client connection by calling tls_accept_socket(3) on an already established socket connection.</p>
<p>Two functions are provided for input and output, tls_read(3) and tls_write(3). Both automatically perform the tls_handshake(3) when needed.</p>
<p>The properties of established TLS connections can be inspected with the functions described in tls_conn_version(3) and tls_ocsp_process_response(3).</p>
<p>After use, a TLS connection should be closed with tls_close(3) and then freed by calling tls_free(3).</p>
<p>When no more contexts are to be configured, the configuration object should be freed by calling <code>tls_config_free</code>(). It is safe to call <code>tls_config_free</code>() as soon as the final call to <code>tls_configure</code>() has been made. If <var>config</var> is <code>NULL</code>, no action occurs.</p> <h2>RETURN VALUES</h2>
<p><code>tls_init</code>() returns 0 on success or -1 on error.</p>
<p><code>tls_config_new</code>() returns <code>NULL</code> on error or an out of memory condition.</p>
<p><code>tls_config_error</code>() returns <code>NULL</code> if no error occurred with <var>config</var> at all, or if memory allocation failed while trying to assemble the string describing the most recent error related to <var>config</var>.</p> <h2>SEE ALSO</h2>
<p>tls_accept_socket(3), tls_client(3), tls_config_ocsp_require_stapling(3), tls_config_set_protocols(3), tls_config_verify(3), tls_conn_version(3), tls_connect(3), tls_load_file(3), tls_ocsp_process_response(3), tls_read(3)</p> <h2>HISTORY</h2>
<p>The <code>tls</code> API first appeared in OpenBSD 5.6 as a response to the unnecessary challenges other APIs present in order to use them safely.</p>
<p>All functions were renamed from <code>ressl_*</code>() to <code>tls_*</code>() for OpenBSD 5.7.</p>
<p><code>tls_config_error</code>() appeared in OpenBSD 6.0.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; <br/> Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt;</p>
<p>Many others contributed to various parts of the library; see the individual manual pages for more information.</p> <h2>CAVEATS</h2>
<p>The function <code>tls_config_error</code>() returns an internal pointer. It must not be freed by the application, or a double free error will occur. The pointer will become invalid when the next error occurs with <var>config</var>. Consequently, if the application may need the message at a later time, it has to copy the string before calling the next <b>libtls</b> function involving <var>config</var>, or a segmentation fault or read access to unintended data is the likely result.</p>

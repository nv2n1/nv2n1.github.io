---
title: "SSL_SESSION_set1_master_key(3)"
name: "ssl_session_set1_master_key"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set1_master_key/"
description: "SSL_get_client_random, SSL_get_server_random, SSL_SESSION_get_master_key, SSL_SESSION_set1_master_key – get internal TLS/SSL random values and get/set master key"
---

<p>SSL_get_client_random, SSL_get_server_random, SSL_SESSION_get_master_key, SSL_SESSION_set1_master_key – get internal TLS/SSL random values and get/set master key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 size_t SSL_get_client_random(const SSL *ssl, unsigned char *out, size_t outlen);
 size_t SSL_get_server_random(const SSL *ssl, unsigned char *out, size_t outlen);
 size_t SSL_SESSION_get_master_key(const SSL_SESSION *session,
                                   unsigned char *out, size_t outlen);
 int SSL_SESSION_set1_master_key(SSL_SESSION *sess, const unsigned char *in,
                                 size_t len);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_client_random()</b> extracts the random value sent from the client to the server during the initial SSL/TLS handshake. It copies as many bytes as it can of this value into the buffer provided in <b>out</b>, which must have at least <b>outlen</b> bytes available. It returns the total number of bytes that were actually copied. If <b>outlen</b> is zero, <b>SSL_get_client_random()</b> copies nothing, and returns the total size of the client_random value.</p>
<p><b>SSL_get_server_random()</b> behaves the same, but extracts the random value sent from the server to the client during the initial SSL/TLS handshake.</p>
<p><b>SSL_SESSION_get_master_key()</b> behaves the same, but extracts the master secret used to guarantee the security of the SSL/TLS session. This one can be dangerous if misused; see NOTES below.</p>
<p><b>SSL_SESSION_set1_master_key()</b> sets the master key value associated with the SSL_SESSION <b>sess</b>. For example, this could be used to set up a session based PSK (see <b>SSL_CTX_set_psk_use_session_callback</b>(3)). The master key of length <b>len</b> should be provided at <b>in</b>. The supplied master key is copied by the function, so the caller is responsible for freeing and cleaning any memory associated with <b>in</b>. The caller must ensure that the length of the key is suitable for the ciphersuite associated with the SSL_SESSION.</p> <h2>NOTES</h2>
<p>You probably shouldn't use these functions.</p>
<p>These functions expose internal values from the TLS handshake, for use in low-level protocols. You probably should not use them, unless you are implementing something that needs access to the internal protocol details.</p>
<p>Despite the names of <b>SSL_get_client_random()</b> and <b>SSL_get_server_random()</b>, they ARE NOT random number generators. Instead, they return the mostly-random values that were already generated and used in the TLS protocol. Using them in place of <b>RAND_bytes()</b> would be grossly foolish.</p>
<p>The security of your TLS session depends on keeping the master key secret: do not expose it, or any information about it, to anybody. If you need to calculate another secret value that depends on the master secret, you should probably use <b>SSL_export_keying_material()</b> instead, and forget that you ever saw these functions.</p>
<p>In current versions of the TLS protocols, the length of client_random (and also server_random) is always SSL3_RANDOM_SIZE bytes. Support for other outlen arguments to the SSL_get_*<b>_random()</b> functions is provided in case of the unlikely event that a future version or variant of TLS uses some other length there.</p>
<p>Finally, though the &quot;client_random&quot; and &quot;server_random&quot; values are called &quot;random&quot;, many TLS implementations will generate four bytes of those values based on their view of the current time.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_set1_master_key()</b> returns 1 on success or 0 on failure.</p>
<p>For the other functions, if <b>outlen</b> is greater than 0 then these functions return the number of bytes actually copied, which will be less than or equal to <b>outlen</b>. If <b>outlen</b> is 0 then these functions return the maximum number of bytes they would copy -- that is, the length of the underlying field.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>SSL_export_keying_material</b>(3), <b>SSL_CTX_set_psk_use_session_callback</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

---
title: "ne_ssl_set_protovers(3)"
name: "ne_ssl_set_protovers"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_set_protovers/"
description: "ne_ssl_set_protovers – set session SSL/TLS minimum or maximum protocol version"
---

<p>ne_ssl_set_protovers – set session SSL/TLS minimum or maximum protocol version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
int ne_ssl_set_protovers(ne_session *sess, enum ne_ssl_protocol min, enum ne_ssl_protocol max);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_set_protovers</b> function sets the minimum and/or maximum SSL/TLS version. Either minimum and/or maximum may be specified as <b>NE_SSL_PROTO_UNSPEC</b>, in which case no limit is imposed.</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_ssl_set_protovers</b> function returns zero on success or non-zero on error. Errors include an invalid range (minimum above maximum), or if the protocol version is not supported by the SSL/TLS toolkit in use, or if SSL/TLS is not in use for the session.</p> <h2>HISTORY</h2>
<p><b>ne_ssl_set_protovers</b> is available in neon 0.34.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>ne_ssl_proto_name</b>(3), <b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>

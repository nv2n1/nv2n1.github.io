---
title: "ne_ssl_proto_name(3)"
name: "ne_ssl_proto_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_proto_name/"
description: "ne_ssl_proto_name – SSL/TLS protocol version to name mapping"
---

<p>ne_ssl_proto_name – SSL/TLS protocol version to name mapping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
const char *ne_ssl_proto_name(enum ne_ssl_protocol proto);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_proto_name</b> function returns a human-readable name for a SSL/TLS version constant. The set of versions currently are as follows:</p>
<p><b>NE_SSL_PROTO_UNSPEC</b></p>
<p>unspecified/unknown version</p>
<p><b>NE_SSL_PROTO_SSL3</b></p>
<p>SSL v3</p>
<p><b>NE_SSL_PROTO_TLS_1_0</b></p>
<p>TLS v1.0</p>
<p><b>NE_SSL_PROTO_TLS_1_1</b></p>
<p>TLS v1.1</p>
<p><b>NE_SSL_PROTO_TLS_1_2</b></p>
<p>TLS v1.2</p>
<p><b>NE_SSL_PROTO_TLS_1_3</b></p>
<p>TLS v1.3</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_ssl_proto_name</b> function always returns a non-NULL string even if the version constant is not valid.</p> <h2>HISTORY</h2>
<p><b>ne_ssl_proto_name</b> is available in neon 0.34.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>ne_ssl_set_protovers</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>

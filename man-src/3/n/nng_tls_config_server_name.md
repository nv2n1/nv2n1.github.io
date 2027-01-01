---
title: "nng_tls_config_server_name(3)"
name: "nng_tls_config_server_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_server_name/"
description: "nng_tls_config_server_name – configure remote server name"
---

<p>nng_tls_config_server_name – configure remote server name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_server_name(nng_tls_config *cfg, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_server_name() function configures the remote server name to be used by a client when connection to a server. The supplied <i>name</i> is used when comparing the identity in the server’s certificate. Furthermore, when Server Name Indication (SNI) is used, the <i>name</i> may be sent to the server as a hint to tell it which of several possible certificates should be used.</p>

<p><br/>
<b>Tip</b></p><p>This function is only useful in configuring client behavior.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng_tls_config_auth_mode(3tls), nng(7)</p>

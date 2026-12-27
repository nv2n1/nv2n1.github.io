---
title: "OSSL_LIB_CTX_get_conf_diagnostics(3)"
name: "ossl_lib_ctx_get_conf_diagnostics"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_lib_ctx_get_conf_diagnostics/"
description: "OSSL_LIB_CTX_set_conf_diagnostics, OSSL_LIB_CTX_get_conf_diagnostics – Set and get configuration diagnostics"
---

<p>OSSL_LIB_CTX_set_conf_diagnostics, OSSL_LIB_CTX_get_conf_diagnostics – Set and get configuration diagnostics</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 void OSSL_LIB_CTX_set_conf_diagnostics(OSSL_LIB_CTX *ctx, int value);
 int OSSL_LIB_CTX_get_conf_diagnostics(OSSL_LIB_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_LIB_CTX_set_conf_diagnostics()</b> sets the value of the configuration diagnostics flag. If <i>value</i> is nonzero subsequent parsing and application of configuration data can report errors that would otherwise be ignored. In particular any errors in the ssl configuration module will cause a failure of <b>SSL_CTX_new</b>(3) and <b>SSL_CTX_new_ex</b>(3) calls. The configuration diagnostics flag can be also set when a configuration file is being loaded into <b>OSSL_LIB_CTX</b> with <b>OSSL_LIB_CTX_load_config</b>(3). If the configuration sets a <b>config_diagnostics</b> value as described in <b>config</b>(5), it will override the value set by <b>OSSL_LIB_CTX_set_conf_diagnostics()</b> before loading the configuration file.</p>
<p><b>OSSL_LIB_CTX_get_conf_diagnostics()</b> returns the current value of the configuration diagnostics flag.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_LIB_CTX_get_conf_diagnostics()</b> returns 0 if the configuration diagnostics should not be performed, nonzero otherwise.</p> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_new</b>(3), <b>OSSL_LIB_CTX_load_config</b>(3), <b>config</b>(5)</p> <h2>HISTORY</h2>
<p>The functions described on this page were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

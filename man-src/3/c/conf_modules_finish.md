---
title: "CONF_modules_finish(3)"
name: "conf_modules_finish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-conf_modules_finish/"
description: "CONF_modules_free, CONF_modules_finish, CONF_modules_unload – OpenSSL configuration cleanup functions"
---

<p>CONF_modules_free, CONF_modules_finish, CONF_modules_unload – OpenSSL configuration cleanup functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/conf.h&gt;
 void CONF_modules_finish(void);
 void CONF_modules_unload(int all);</code></pre><p>The following functions have been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void CONF_modules_free(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>CONF_modules_free()</b> closes down and frees up all memory allocated by all configuration modules. Normally, in versions of OpenSSL prior to 1.1.0, applications called <b>CONF_modules_free()</b> at exit to tidy up any configuration performed.</p>
<p><b>CONF_modules_finish()</b> calls each configuration modules <b>finish</b> handler to free up any configuration that module may have performed.</p>
<p><b>CONF_modules_unload()</b> finishes and unloads configuration modules. If <b>all</b> is set to <b>0</b> only modules loaded from DSOs will be unloads. If <b>all</b> is <b>1</b> all modules, including built-in modules will be unloaded.</p> <h2>RETURN VALUES</h2>
<p>None of the functions return a value.</p> <h2>SEE ALSO</h2>
<p><b>config</b>(5), <b>OPENSSL_config</b>(3), <b>CONF_modules_load_file_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>CONF_modules_free()</b> was deprecated in OpenSSL 1.1.0; do not use it. For more information see <b>OPENSSL_init_crypto</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

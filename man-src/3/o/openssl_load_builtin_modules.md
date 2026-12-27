---
title: "OPENSSL_load_builtin_modules(3)"
name: "openssl_load_builtin_modules"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_load_builtin_modules/"
description: "OPENSSL_load_builtin_modules, ASN1_add_oid_module – add standard configuration modules"
---

<p>OPENSSL_load_builtin_modules, ASN1_add_oid_module – add standard configuration modules</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/conf.h&gt;
 void OPENSSL_load_builtin_modules(void);
 void ASN1_add_oid_module(void);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>OPENSSL_load_builtin_modules()</b> adds all the standard OpenSSL configuration modules to the internal list. They can then be used by the OpenSSL configuration code.</p>
<p><b>ASN1_add_oid_module()</b> adds just the ASN1 OBJECT module.</p> <h2>NOTES</h2>
<p>If the simple configuration function <b>OPENSSL_config()</b> is called then <b>OPENSSL_load_builtin_modules()</b> is called automatically.</p>
<p>Applications which use the configuration functions directly will need to call <b>OPENSSL_load_builtin_modules()</b> themselves <i>before</i> any other configuration code.</p>
<p>Applications should call <b>OPENSSL_load_builtin_modules()</b> to load all configuration modules instead of adding modules selectively: otherwise functionality may be missing from the application if an when new modules are added.</p> <h2>RETURN VALUES</h2>
<p>None of the functions return a value.</p> <h2>SEE ALSO</h2>
<p><b>config</b>(5), <b>OPENSSL_config</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

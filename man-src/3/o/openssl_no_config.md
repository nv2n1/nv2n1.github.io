---
title: "OPENSSL_no_config(3)"
name: "openssl_no_config"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_no_config/"
description: "OPENSSL_config, OPENSSL_no_config – simple OpenSSL configuration functions"
---

<p>OPENSSL_config, OPENSSL_no_config – simple OpenSSL configuration functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/conf.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void OPENSSL_config(const char *appname);
 void OPENSSL_no_config(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>OPENSSL_config()</b> configures OpenSSL using the standard <b>openssl.cnf</b> and reads from the application section <b>appname</b>. If <b>appname</b> is NULL then the default section, <b>openssl_conf</b>, will be used. Errors are silently ignored. Multiple calls have no effect.</p>
<p><b>OPENSSL_no_config()</b> disables configuration. If called before <b>OPENSSL_config()</b> no configuration takes place.</p>
<p>If the application is built with <b>OPENSSL_LOAD_CONF</b> defined, then a call to <b>OpenSSL_add_all_algorithms()</b> will implicitly call <b>OPENSSL_config()</b> first.</p> <h2>NOTES</h2>
<p>The <b>OPENSSL_config()</b> function is designed to be a very simple &quot;call it and forget it&quot; function. It is however <b>much</b> better than nothing. Applications which need finer control over their configuration functionality should use the configuration functions such as <b>CONF_modules_load()</b> directly. This function is deprecated and its use should be avoided. Applications should instead call <b>CONF_modules_load()</b> during initialization (that is before starting any threads).</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>OPENSSL_CONF</b></dt> 
<dd>The path to the config file. Ignored in set-user-ID and set-group-ID programs.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Neither <b>OPENSSL_config()</b> nor <b>OPENSSL_no_config()</b> return a value.</p> <h2>SEE ALSO</h2>
<p><b>config</b>(5), <b>CONF_modules_load_file</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>OPENSSL_no_config()</b> and <b>OPENSSL_config()</b> functions were deprecated in OpenSSL 1.1.0 by <b>OPENSSL_init_crypto()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

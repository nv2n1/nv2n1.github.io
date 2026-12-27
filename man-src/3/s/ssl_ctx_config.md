---
title: "SSL_CTX_config(3)"
name: "ssl_ctx_config"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_config/"
description: "SSL_CTX_config, SSL_config – configure SSL_CTX or SSL structure"
---

<p>SSL_CTX_config, SSL_config – configure SSL_CTX or SSL structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_config(SSL_CTX *ctx, const char *name);
 int SSL_config(SSL *s, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>SSL_CTX_config()</b> and <b>SSL_config()</b> apply additional configuration settings to an <b>SSL_CTX</b> or <b>SSL</b> structure using the configuration <b>name</b>. The <b>name</b> must match a parameter in the configuration file's <b>ssl</b> module section, whose value is the name of another section with SSL configuration commands. See <b>SSL_CONF_cmd</b>(3) for a description of the available commands.</p>
<p>By calling <b>SSL_CTX_config()</b> or <b>SSL_config()</b> an application can perform many complex tasks based on the contents of the configuration file: greatly simplifying application configuration code. Some future-proofing can be attained this way: the specified configuration section can specify settings supported by the run-time version of OpenSSL that were not known at the time the application code was written.</p>
<p>A configuration file must have been previously loaded, for example using <b>CONF_modules_load_file</b>(3). See <b>config</b>(5) for details of the configuration file syntax. In most applications the default <b>openssl.cnf</b> file is loaded automatically as part of library initialisation.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_config()</b> and <b>SSL_config()</b> return 1 for success or 0 if an error occurred.</p> <h2>EXAMPLES</h2>
<p>If, for example, the loaded configuration file contains the following:</p>

<pre> # Top level &quot;default&quot; section, if no application name was specified as part
 # initialisation, it defaults to &quot;openssl_conf&quot;.
 openssl_conf = openssl_init
 [openssl_init]
 # SSL module initialisation
 ssl_conf = ssl_init
 [ssl_init]
 system_default = default_ssl_settings
 tweaks_for_tls12 = tls12_custom_settings
 tweaks_for_tls13 = tls13_custom_settings
 [default_ssl_settings]
 MinProtocol = TLSv1.2
 # Defaults are typically the wisest choice, override only with good cause.
 MinProtocol = ...
 Ciphers = ...
 Groups = ...
 SignatureAlgorithms = ...
 [tls12_custom_settings]
 # Defaults are typically the wisest choice, override only with good cause.
 MaxProtocol = TLSv1.2
 ...
 [tls13_custom_settings]
 # Defaults are typically the wisest choice, override only with good cause.
 MinProtocol = TLSv1.3
 ...
</pre>
<p>An application that wants to only use &quot;TLS 1.2&quot; might call:</p>

<pre> /* Initialised per &quot;system_default&quot; settings */
 if ((ctx = SSL_CTX_new(TLS_server_method())) == NULL) {
     fprintf(stderr, &quot;Error creating the SSL context.\n&quot;);
     goto err;
 }
 /*
  * Further tweaks per the &quot;ssl&quot; module &quot;tweaks_for_tls12&quot; setting, i.e. the
  * configuration file's &quot;tls12_custom_settings&quot; section.
  */
 if (SSL_CTX_config(ctx, &quot;tweaks_for_tls12&quot;) == 0) {
     fprintf(stderr, &quot;Error applying 'tweaks_for_tls12' context configuration.\n&quot;);
     goto err;
 }
</pre>
<p>The setting of the protocol version ceiling and any other settings relevant to TLS 1.2 are in the configuration file, and don't need to be hard-coded in the application. Similarly, using &quot;tweaks_for_tls13&quot; as the configuration <b>name</b> applies the corresponding settings from the &quot;tls13_custom_settings&quot; section (per the SSL module &quot;tweaks_for_tls13&quot; parameter).</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>config</b>(5), <b>SSL_CONF_cmd</b>(3), <b>SSL_CTX_new</b>(3), <b>CONF_modules_load_file</b>(3), <b>OPENSSL_init_ssl</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_CTX_config()</b> and <b>SSL_config()</b> functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

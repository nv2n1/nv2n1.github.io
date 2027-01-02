---
title: "nng_tls_options(5)"
name: "nng_tls_options"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_tls_options/"
description: "nng_tls_options – TLS-specific options"
---

<p>nng_tls_options – TLS-specific options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#define NNG_OPT_TLS_AUTH_MODE      "tls-authmode"
#define NNG_OPT_TLS_CA_FILE        "tls-ca-file"
#define NNG_OPT_TLS_CERT_KEY_FILE  "tls-cert-key-file"
#define NNG_OPT_TLS_CONFIG         "tls-config"
#define NNG_OPT_TLS_SERVER_NAME    "tls-server-name"
#define NNG_OPT_TLS_VERIFIED       "tls-verified"
#define NNG_OPT_TLS_PEER_CN        "tls-peer-cn"
#define NNG_OPT_TLS_PEER_ALT_NAMES "tls-peer-alt-names"</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the various standard options that can be set or retrieved on objects using TLS.</p>
<p>The option names should always be used by their symbolic definitions.</p>
<p>In the following list of options, the name of the option is supplied, along with the data type of the underlying value.</p>
<p>Some options are only meaningful or supported in certain contexts, or may have other access restrictions. An attempt has been made to include details about such restrictions in the description of the option.</p> <h3>TLS Options</h3>
<p><br/>
<b>Note</b></p><p>Options for configuring TLS are deprecated and may <br/> not be present in a future release. These options are NNG_OPT_TLS_AUTH_MODE, NNG_OPT_TLS_CA_FILE, NNG_OPT_TLS_CERT_KEY_FILE, and NNG_OPT_TLS_SERVER_NAME. Applications should switch to using the NNG_OPT_TLS_CONFIG option and working with nng_tls_config objects.</p>
 <p>NNG_OPT_TLS_AUTH_MODE</p>
<p>(int) Write-only option used to configure the authentication mode used. See nng_tls_config_auth_mode() for more details.</p>
<p>NNG_OPT_TLS_CA_FILE</p>
<p>(string) Write-only option naming a file containing certificates to use for peer validation. See nng_tls_config_ca_file() for more information.</p>
<p>NNG_OPT_TLS_CERT_KEY_FILE</p>
<p>(string) Write-only option naming a file containing the local certificate and associated private key. The private key used must be unencrypted. See nng_tls_config_own_cert() for more information.</p>
<p>NNG_OPT_TLS_CONFIG</p>
<p>(nng_tls_config *) This option references the underlying TLS configuration object. A hold is placed on the underlying configuration object before returning it.</p>
<p><br/>
<b>Note</b></p><p>The caller should release the hold with <br/> nng_tls_config_free() when it no longer needs the TLS configuration object.</p>
 <p>NNG_OPT_TLS_SERVER_NAME</p>
<p>(string) This write-only option is used to specify the name of the server. When used with a dialer, this potentially configures SNI (server name indication, which is used as a hint by a multihosting server to choose the appropriate certificate to provide) and also is used to validate the name presented in the server’s x509 certificate.</p>
<p>NNG_OPT_TLS_VERIFIED</p>
<p>(bool) This read-only option indicates whether the remote peer has been properly verified using TLS authentication. May return incorrect results if peer authentication is disabled.</p>
<p>NNG_OPT_TLS_PEER_CN</p>
<p>(string) This read-only option returns the common name of the peer certificate. May return incorrect results if peer authentication is disabled.</p>
<p>NNG_OPT_TLS_PEER_ALT_NAMES</p>
<p>(string) This read-only option returns string list with the subject alternative names of the peer certificate. May return incorrect results if peer authentication is disabled.</p> <h3>Inherited Options</h3>
<p>Generally, the following option values are also available for TLS objects, when appropriate for the context:</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p>

<p>•NNG_OPT_TCP_KEEPALIVE</p>

<p>•NNG_OPT_TCP_NODELAY</p> <h2>SEE ALSO</h2>
<p>nng_options(5) nng_tcp_options(5) nng_tls_config(5), nng(7)</p>

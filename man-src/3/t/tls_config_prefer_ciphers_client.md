---
title: "tls_config_prefer_ciphers_client(3)"
name: "tls_config_prefer_ciphers_client"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_prefer_ciphers_client/"
description: "tls_config_prefer_ciphers_client – TLS protocol and cipher selection"
---

<p><code>tls_config_set_protocols</code>, <code>tls_config_parse_protocols</code>, <code>tls_config_set_alpn</code>, <code>tls_config_set_ciphers</code>, <code>tls_config_set_dheparams</code>, <code>tls_config_set_ecdhecurves</code>, <code>tls_config_prefer_ciphers_client</code>, <code>tls_config_prefer_ciphers_server</code> – TLS protocol and cipher selection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_config_set_protocols(struct tls_config *config, uint32_t protocols);
int
tls_config_parse_protocols(uint32_t *protocols, const char *protostr);
int
tls_config_set_alpn(struct tls_config *config, const char *alpn);
int
tls_config_set_ciphers(struct tls_config *config, const char *ciphers);
int
tls_config_set_dheparams(struct tls_config *config, const char *params);
int
tls_config_set_ecdhecurves(struct tls_config *config, const char *curves);
void
tls_config_prefer_ciphers_client(struct tls_config *config);
void
tls_config_prefer_ciphers_server(struct tls_config *config);</code></pre><h2>DESCRIPTION</h2>
<p>These functions modify a configuration by setting parameters. The configuration options apply to both clients and servers, unless noted otherwise.</p>
<p><code>tls_config_set_protocols</code>() specifies which versions of the TLS protocol may be used. Possible values are the bitwise OR of:</p>

<ul> <li><code>TLS_PROTOCOL_TLSv1_2</code></li> <li><code>TLS_PROTOCOL_TLSv1_3</code></li>
</ul>
<p>Additionally, the values <code>TLS_PROTOCOL_TLSv1</code> (TLSv1.2, TLSv1.3), <code>TLS_PROTOCOLS_ALL</code> (all supported protocols) and <code>TLS_PROTOCOLS_DEFAULT</code> (TLSv1.2 and TLSv1.3) may be used.</p>
<p>The <code>tls_config_parse_protocols</code>() utility function parses a protocol string and returns the corresponding value via the <var>protocols</var> argument. This value can then be passed to the <code>tls_config_set_protocols</code>() function. The protocol string is a comma or colon separated list of keywords. Valid keywords are:</p>
 <dl> 
<dt><code>tlsv1.2</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>tlsv1.3</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>all</code></dt> 
<dd>(all supported protocols)</dd> 
<dt><code>default</code></dt> 
<dd>(an alias for <code>secure</code>)</dd> 
<dt><code>legacy</code></dt> 
<dd>(an alias for <code>all</code>)</dd> 
<dt><code>secure</code></dt> 
<dd>(currently TLSv1.2 and TLSv1.3)</dd>
</dl> <p>If a value has a negative prefix (in the form of a leading exclamation mark) then it is removed from the list of available protocols, rather than being added to it.</p>
<p><code>tls_config_set_alpn</code>() sets the ALPN protocols that are supported. The alpn string is a comma separated list of protocols, in order of preference.</p>
<p><code>tls_config_set_ciphers</code>() sets the list of ciphers that may be used. Lists of ciphers are specified by name, and the permitted names are:</p>

<ul> <li><code>secure</code> (or alias <code>default</code>)</li> <li><code>compat</code></li> <li><code>legacy</code></li> <li><code>insecure</code> (or alias <code>all</code>)</li>
</ul>
<p>Alternatively, libssl cipher strings can be specified. See the CIPHERS section of openssl(1) for further information.</p>
<p><code>tls_config_set_dheparams</code>() specifies the parameters that will be used during Diffie-Hellman Ephemeral (DHE) key exchange. Possible values are:</p>

<ul> <li><code>none</code></li> <li><code>auto</code></li> <li><code>legacy</code></li>
</ul>
<p>In <code>auto</code> mode, the key size for the ephemeral key is automatically selected based on the size of the private key being used for signing. In <code>legacy</code> mode, 1024 bit ephemeral keys are used. The default value is <code>none</code>, which disables DHE key exchange.</p>
<p><code>tls_config_set_ecdhecurves</code>() specifies the names of the elliptic curves that may be used during Elliptic Curve Diffie-Hellman Ephemeral (ECDHE) key exchange. This is a comma separated list, given in order of preference. The special value of &quot;default&quot; will use the default curves (currently X25519, P-256 and P-384). This function replaces <code>tls_config_set_ecdhecurve</code>(), which is deprecated.</p>
<p><code>tls_config_prefer_ciphers_client</code>() prefers ciphers in the client's cipher list when selecting a cipher suite (server only). This is considered to be less secure than preferring the server's list.</p>
<p><code>tls_config_prefer_ciphers_server</code>() prefers ciphers in the server's cipher list when selecting a cipher suite (server only). This is considered to be more secure than preferring the client's list and is the default.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_config_ocsp_require_stapling(3), tls_config_set_session_id(3), tls_config_verify(3), tls_init(3), tls_load_file(3)</p> <h2>HISTORY</h2>
<p><code>tls_config_set_ciphers</code>() appeared in OpenBSD 5.6 and got its final name in OpenBSD 5.7.</p>
<p><code>tls_config_set_protocols</code>(), <code>tls_config_parse_protocols</code>(), <code>tls_config_set_dheparams</code>(), and <code>tls_config_set_ecdhecurve</code>() appeared in OpenBSD 5.7, <code>tls_config_prefer_ciphers_client</code>() and <code>tls_config_prefer_ciphers_server</code>() in OpenBSD 5.9, and <code>tls_config_set_alpn</code>() in OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; with contributions from <br/> Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt; (<code>tls_config_set_ciphers</code>()) and <br/> Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt; (<code>tls_config_set_ecdhecurve</code>())</p>

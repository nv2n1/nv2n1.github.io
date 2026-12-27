---
title: "ne_session_system_proxy(3)"
name: "ne_session_system_proxy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_session_system_proxy/"
description: "ne_session_proxy, ne_session_socks_proxy, ne_session_system_proxy, ne_set_addrlist – configure proxy servers"
---

<p>ne_session_proxy, ne_session_socks_proxy, ne_session_system_proxy, ne_set_addrlist – configure proxy servers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
void ne_session_proxy(ne_session *session, const char *hostname, unsigned int port);
void ne_session_system_proxy(ne_session *session, unsigned int flags);
void ne_session_socks_proxy(ne_session *session, enum ne_sock_sversion version, const char *hostname, unsigned int port, const char *username, const char *password);
void ne_set_addrlist(ne_session *session, const ne_inet_addr **addrlist, size_t count);</code></pre><h2>DESCRIPTION</h2>
<p>One (and no more than one) of the functions <b>ne_session_proxy</b>, <b>ne_session_system_proxy</b>, <b>ne_session_socks_proxy</b>, <b>ne_set_addrlist</b> can be used to configure a proxy server for a given session object. If more than one function is invoked for any given session object, only the last call has effect. If one of the functions is to be used, it must be used before the creation of any request object for the session.</p>
<p>The <i>hostname</i> parameter used with <b>ne_session_proxy</b> and <b>ne_session_socks_proxy</b> must follow the same rules as the <i>host</i> for <b>ne_session_create</b>; see <b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3) for examples.</p> <h3>HTTP proxy specification</h3>
<p>The <b>ne_session_proxy</b> function configures use of an HTTP proxy server for the session, the location of which is given by the <i>hostname</i> and <i>port</i> parameters. If the proxy requires authentication, <b><a href="/docs/linux/man/3-ne_set_proxy_auth/">ne_set_proxy_auth</a></b>(3) should be used.</p> <h3>System proxy configuration</h3>
<p>The <b>ne_session_system_proxy</b> function configures the session to use any proxy servers specified by the system configuration. Support for this function is platform-specific; if unsupported, the function has no effect.</p> <h3>SOCKS proxy configuration</h3>
<p>The <b>ne_session_socks_proxy</b> function configures the session to use a SOCKS proxy. The <i>version</i> indicates which version of the SOCKS protocol should be used. The <i>hostname</i> and <i>port</i> parameters specify the SOCKS proxy location. Note that a server with only an IPv6 address cannot be used with SOCKS v4 or v4A. The interpretation of the other arguments depends on the version specified:</p>
<p><b>NE_SOCK_SOCKSV4</b> (version 4)</p>
<p>The <i>username</i> parameter must be non-NULL; the <i>password</i> parameter is ignored.</p>
<p><b>NE_SOCK_SOCKSV4A</b> (version 4A)</p>
<p>The <i>username</i> parameter must be non-NULL; the <i>password</i> parameter is ignored.</p>
<p><b>NE_SOCK_SOCKSV5</b> (version 5)</p>
<p>The <i>username</i> parameter may be NULL; if it is non-NULL, the <i>password</i> parameter must also be non-NULL; otherwise, it is ignored..</p> <h3>Origin server address override</h3>
<p>The <b>ne_set_addrlist</b> function forces use of an address and port the a specified list when establishing a TCP connection, ignoring the &quot;real&quot; hostname and port identifying the origin server for the session (as passed to <b>ne_session_create</b>). The origin server's &quot;real&quot; hostname and port will still be used in the Host header in HTTP requests. When a connection is required, the library will iterate through the <i>addrlist</i> list, attempting to connect to the address <i>addrlist[0]</i> through to <i>addrlist[count-1]</i> in turn, until a connection can be established.</p> <h2>RETURN VALUES</h2>
<p>None of the functions described here has a return value.</p> <h2>EXAMPLES</h2>
<p>Create and destroy a session:</p>
 <pre>ne_session *sess;
sess = ne_session_create(&quot;http&quot;, &quot;host.example.com&quot;, 80);
ne_session_proxy(sess, &quot;proxy.example.com&quot;, 3128);
/* ... use sess ... */
ne_session_destroy(sess);</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_proxy_auth/">ne_set_proxy_auth</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>

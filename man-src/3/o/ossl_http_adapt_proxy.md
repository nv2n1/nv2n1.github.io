---
title: "OSSL_HTTP_adapt_proxy(3)"
name: "ossl_http_adapt_proxy"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_http_adapt_proxy/"
description: "OSSL_HTTP_adapt_proxy, OSSL_parse_url, OSSL_HTTP_parse_url, OCSP_parse_url – http utility functions"
---

<p>OSSL_HTTP_adapt_proxy, OSSL_parse_url, OSSL_HTTP_parse_url, OCSP_parse_url – http utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/http.h&gt;
 const char *OSSL_HTTP_adapt_proxy(const char *proxy, const char *no_proxy,
                                   const char *server, int use_ssl);
 int OSSL_parse_url(const char *url, char **pscheme, char **puser, char **phost,
                    char **pport, int *pport_num,
                    char **ppath, char **pquery, char **pfrag);
 int OSSL_HTTP_parse_url(const char *url,
                         int *pssl, char **puser, char **phost,
                         char **pport, int *pport_num,
                         char **ppath, char **pquery, char **pfrag);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int OCSP_parse_url(const char *url, char **phost, char **pport, char **ppath,
                    int *pssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_HTTP_adapt_proxy()</b> determines whether a proxy should be used when connecting to the given <i>server</i>. It takes an optional proxy hostname <i>proxy</i> and returns it transformed according to the optional <i>no_proxy</i> parameter, <i>server</i>, <i>use_ssl</i>, and the applicable environment variable, as follows. If <i>proxy</i> is NULL, take any default value from the &quot;http_proxy&quot; environment variable, or from &quot;https_proxy&quot; if <i>use_ssl</i> is nonzero. If this still does not yield a proxy hostname, take any further default value from the &quot;HTTP_PROXY&quot; environment variable, or from &quot;HTTPS_PROXY&quot; if <i>use_ssl</i> is nonzero. Return the determined proxy host if <i>server</i> is the empty string or <i>server</i> is not in the exclusion list. The exclusion list is a list of server hosts separated by &quot;,&quot; and/or whitespace. They may be given via the <i>no_proxy</i> parameter. If it is NULL, the exclusion list is taken from the &quot;no_proxy&quot; environment variable if set, otherwise from &quot;NO_PROXY&quot;. Otherwise return NULL. When <i>server</i> is a string delimited by &quot;[&quot; and &quot;]&quot;, which are used for IPv6 addresses, the enclosing &quot;[&quot; and &quot;]&quot; are stripped prior to comparison.</p>
<p><b>OSSL_parse_url()</b> parses its input string <i>url</i> as a URL of the form &quot;[scheme://][userinfo@]host[:port][/path][?query][#fragment]&quot; and splits it up into scheme, userinfo, host, port, path, query, and fragment components. The host (or server) component may be a DNS name or an IP address where IPv6 addresses must be enclosed in square brackets &quot;[&quot; and &quot;]&quot;. The port component is optional and defaults to 0. If given, it must be in decimal form. If the <i>pport_num</i> argument is not NULL the integer value of the port number is assigned to <i>*pport_num</i> on success. The path component is also optional and defaults to &quot;/&quot;. Each non-NULL result pointer argument <i>pscheme</i>, <i>puser</i>, <i>phost</i>, <i>pport</i>, <i>ppath</i>, <i>pquery</i>, and <i>pfrag</i>, is assigned the respective url component. Any IPv6 address in <i>*phost</i> is enclosed in &quot;[&quot; and &quot;]&quot;. On success, they are guaranteed to contain non-NULL string pointers, else NULL. It is the responsibility of the caller to free them using <b>OPENSSL_free</b>(3). If <i>pquery</i> is NULL, any given query component is handled as part of the path. A string returned via <i>*ppath</i> is guaranteed to begin with a &quot;/&quot; character. For absent scheme, userinfo, port, query, and fragment components an empty string is provided.</p>
<p><b>OSSL_HTTP_parse_url()</b> is a special form of <b>OSSL_parse_url()</b> where the scheme, if given, must be &quot;http&quot; or &quot;https&quot;. If <i>pssl</i> is not NULL, <i>*pssl</i> is assigned 1 in case parsing was successful and the scheme is &quot;https&quot;, else 0. The port component is optional and defaults to 443 if the scheme is &quot;https&quot;, else 80. Note that relative paths must be given with a leading &quot;/&quot;, otherwise the first path element is interpreted as the host.</p>
<p>Calling the deprecated function OCSP_parse_url(url, host, port, path, ssl) is equivalent to OSSL_HTTP_parse_url(url, ssl, NULL, host, port, NULL, path, NULL, NULL).</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_HTTP_adapt_proxy()</b> returns NULL if no proxy is to be used, otherwise a constant proxy hostname string, which is either the proxy name handed in or an environment variable value.</p>
<p><b>OSSL_parse_url()</b>, <b>OSSL_HTTP_parse_url()</b>, and <b>OCSP_parse_url()</b> return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_HTTP_transfer</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_HTTP_adapt_proxy()</b>, <b>OSSL_parse_url()</b> and <b>OSSL_HTTP_parse_url()</b> were added in OpenSSL 3.0. <b>OCSP_parse_url()</b> was deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

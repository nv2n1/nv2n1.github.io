---
title: "vmod_proxy(3)"
name: "vmod_proxy"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_proxy/"
description: "vmod_proxy – Varnish Module to extract TLV attributes from PROXYv2"
---

<p>vmod_proxy - Varnish Module to extract TLV attributes from PROXYv2</p> <h2>SYNOPSIS</h2>
<pre><code>import proxy [as name] [from "path"]
STRING alpn()
STRING authority()
BOOL is_ssl()
BOOL client_has_cert_sess()
BOOL client_has_cert_conn()
INT ssl_verify_result()
STRING ssl_version()
STRING client_cert_cn()
STRING ssl_cipher()
STRING cert_sign()
STRING cert_key()</code></pre><h2>DESCRIPTION</h2>
<p><i>vmod_proxy</i> contains functions to extract proxy-protocol-v2 TLV attributes as described in &lt;https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt&gt;.</p> <h3>STRING alpn()</h3>
<p>Extract ALPN attribute.</p>
<p>Example:</p> 
<pre>set req.http.alpn = proxy.alpn();
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>STRING authority()</h3>
<p>Extract authority attribute. This corresponds to SNI from a TLS connection.</p>
<p>Example:</p> 
<pre>set req.http.authority = proxy.authority();
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>BOOL is_ssl()</h3>
<p>Report if proxy-protocol-v2 has SSL TLV.</p>
<p>Example:</p> 
<pre>if (proxy.is_ssl()) {
        set req.http.ssl-version = proxy.ssl_version();
}
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>BOOL client_has_cert_sess()</h3>
<p>Report if the client provided a certificate at least once over the TLS session this connection belongs to.</p>
<p>Restricted to: <b>client</b>.</p> <h3>BOOL client_has_cert_conn()</h3>
<p>Report if the client provided a certificate over the current connection.</p>
<p>Restricted to: <b>client</b>.</p> <h3>INT ssl_verify_result()</h3>
<p>Report the SSL_get_verify_result from a TLS session. It only matters if client_has_cert_sess() is true. Per default, value is set to 0 (X509_V_OK).</p>
<p>Example:</p> 
<pre>if (proxy.client_has_cert_sess() &amp;&amp; proxy.ssl_verify_result() == 0) {
        set req.http.ssl-verify = &quot;ok&quot;;
}
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>STRING ssl_version()</h3>
<p>Extract SSL version attribute.</p>
<p>Example:</p> 
<pre>set req.http.ssl-version = proxy.ssl_version();
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>STRING client_cert_cn()</h3>
<p>Extract the common name attribute of the client certificate's.</p> <dl> 
<dt><b>Example::</b></dt> 
<dd>set req.http.cert-cn = proxy.client_cert_cn();</dd>
</dl><p>Restricted to: <b>client</b>.</p> <h3>STRING ssl_cipher()</h3>
<p>Extract the SSL cipher attribute.</p>
<p>Example:</p> 
<pre>set req.http.ssl-cipher = proxy.ssl_cipher();
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>STRING cert_sign()</h3>
<p>Extract the certificate signature algorithm attribute.</p>
<p>Example:</p> 
<pre>set req.http.cert-sign = proxy.cert_sign();
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>STRING cert_key()</h3>
<p>Extract the certificate key algorithm attribute.</p>
<p>Example:</p> 
<pre>set req.http.cert-key = proxy.cert_key();
</pre>
<p>Restricted to: <b>client</b>.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></li>
</ul><h2>COPYRIGHT</h2> 
<pre>Copyright (c) 2018 GANDI SAS
All rights reserved.
Author: Emmanuel Hocdet &lt;manu@gandi.net&gt;
SPDX-License-Identifier: BSD-2-Clause
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED.  IN NO EVENT SHALL AUTHOR OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
</pre>

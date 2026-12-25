---
title: "curlopt_proxytype(3)"
name: "curlopt_proxytype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxytype/"
description: "curlopt_proxytype – proxy protocol type"
---

<p>CURLOPT_PROXYTYPE – proxy protocol type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYTYPE, long type);</code></pre><h2>DESCRIPTION</h2>
<p>Pass one of the values below to set the type of the proxy.</p>
<dl> 
<dt>CURLPROXY_HTTP</dt> 
<dd>HTTP Proxy. Default.</dd> 
<dt>CURLPROXY_HTTPS</dt> 
<dd>HTTPS Proxy using HTTP/1. (Added in 7.52.0 for OpenSSL and GnuTLS. Since 7.87.0, it also works for mbedTLS, Rustls, Schannel and wolfSSL.)</dd> 
<dt>CURLPROXY_HTTPS2</dt> 
<dd>HTTPS Proxy and attempt to speak HTTP/2 over it. (Added in 8.1.0)</dd> 
<dt>CURLPROXY_HTTP_1_0</dt> 
<dd>HTTP 1.0 Proxy. This is similar to CURLPROXY_HTTP except it uses HTTP/1.0 for any CONNECT tunneling. It does not change the HTTP version of the actual HTTP requests, controlled by <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURLPROXY_SOCKS4</dt> 
<dd>SOCKS4 Proxy.</dd> 
<dt>CURLPROXY_SOCKS4A</dt> 
<dd>SOCKS4a Proxy. Proxy resolves URL hostname.</dd> 
<dt>CURLPROXY_SOCKS5</dt> 
<dd>SOCKS5 Proxy.</dd> 
<dt>CURLPROXY_SOCKS5_HOSTNAME</dt> 
<dd>SOCKS5 Proxy. Proxy resolves URL hostname.</dd>
</dl>
<p>Often it is more convenient to specify the proxy type with the scheme part of the <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i> string.</p> <h2>DEFAULT</h2>
<p>CURLPROXY_HTTP</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;local.example.com:1080&quot;);
    /* set the proxy type */
    curl_easy_setopt(curl, CURLOPT_PROXYTYPE, CURLPROXY_SOCKS5);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLPROXY_</b>* enums became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a></b>(3)</p>

---
title: "curlopt_http_version(3)"
name: "curlopt_http_version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_http_version/"
description: "curlopt_http_version – HTTP protocol version to use"
---

<p>CURLOPT_HTTP_VERSION – HTTP protocol version to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTP_VERSION, long version);</code></pre><h2>DESCRIPTION</h2>
<p>Pass <i>version</i> a long, set to one of the values described below. They ask libcurl to use the specific HTTP versions.</p>
<p>Note that the HTTP version is a request. libcurl still prioritizes to reuse existing connections so it might then reuse a connection using an HTTP version you have not asked for.</p>
<dl> 
<dt>CURL_HTTP_VERSION_NONE</dt> 
<dd>We do not care about what version the library uses. libcurl uses whatever it thinks fit.</dd> 
<dt>CURL_HTTP_VERSION_1_0</dt> 
<dd>Enforce HTTP 1.0 requests.</dd> 
<dt>CURL_HTTP_VERSION_1_1</dt> 
<dd>Enforce HTTP 1.1 requests.</dd> 
<dt>CURL_HTTP_VERSION_2_0</dt> 
<dd>Attempt HTTP 2 requests. libcurl falls back to HTTP 1.1 if HTTP 2 cannot be negotiated with the server. <p>When libcurl uses HTTP/2 over HTTPS, it does not itself insist on TLS 1.2 or higher even though that is required by the specification. A user can add this version requirement with <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</p> <p>The alias <i>CURL_HTTP_VERSION_2</i> was added to better reflect the actual protocol name.</p> </dd> 
<dt>CURL_HTTP_VERSION_2TLS</dt> 
<dd>Attempt HTTP 2 over TLS (HTTPS) only. libcurl falls back to HTTP 1.1 if HTTP 2 cannot be negotiated with the HTTPS server. For clear text HTTP servers, libcurl uses 1.1.</dd> 
<dt>CURL_HTTP_VERSION_2_PRIOR_KNOWLEDGE</dt> 
<dd>Issue non-TLS HTTP requests using HTTP/2 without HTTP/1.1 Upgrade. It requires prior knowledge that the server supports HTTP/2 straight away. HTTPS requests still do HTTP/2 the standard way with negotiated protocol version in the TLS handshake. <p>Since 8.10.0 if this option is set for an HTTPS request then the application layer protocol version (ALPN) offered to the server is only HTTP/2. Prior to that both HTTP/1.1 and HTTP/2 were offered.</p> </dd> 
<dt>CURL_HTTP_VERSION_3</dt> 
<dd>(Added in 7.66.0) This option makes libcurl attempt to use HTTP/3 to the host given in the URL, with fallback to earlier HTTP versions if needed.</dd> 
<dt>CURL_HTTP_VERSION_3ONLY</dt> 
<dd>(Added in 7.88.0) Setting this makes libcurl attempt to use HTTP/3 directly to server given in the URL and does not downgrade to earlier HTTP version if the server does not support HTTP/3.</dd>
</dl> <h2>DEFAULT</h2>
<p>Since curl 8.13.0: CURL_HTTP_VERSION_NONE</p>
<p>Since curl 7.62.0: CURL_HTTP_VERSION_2TLS</p>
<p>Before that: CURL_HTTP_VERSION_1_1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTP_VERSION, CURL_HTTP_VERSION_2TLS);
    result = curl_easy_perform(curl);
    if(result == CURLE_HTTP_RETURNED_ERROR) {
      /* an HTTP response error problem */
    }
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_HTTP_VERSION_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ALTSVC</b>(3), <b>CURLOPT_HTTP09_ALLOWED</b>(3), <b><a href="/docs/linux/man/3-curlopt_http200aliases/">CURLOPT_HTTP200ALIASES</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3)</p>

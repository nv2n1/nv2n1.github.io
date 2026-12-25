---
title: "curlopt_ssl_enable_npn(3)"
name: "curlopt_ssl_enable_npn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_enable_npn/"
description: "curlopt_ssl_enable_npn – use NPN"
---

<p>CURLOPT_SSL_ENABLE_NPN – use NPN</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_ENABLE_NPN, long npn);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated. Setting this option has no function.</p>
<p>Pass a long as parameter, 0 or 1 where 1 is for enable and 0 for disable. This option enables/disables NPN in the SSL handshake (if the SSL backend libcurl is built to use supports it), which can be used to negotiate http2.</p> <h2>DEFAULT</h2>
<p>1, enabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSL_ENABLE_NPN, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.86.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.36.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssl_enable_alpn/">CURLOPT_SSL_ENABLE_ALPN</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a></b>(3)</p>

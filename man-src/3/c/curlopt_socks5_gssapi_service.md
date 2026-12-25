---
title: "curlopt_socks5_gssapi_service(3)"
name: "curlopt_socks5_gssapi_service"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_socks5_gssapi_service/"
description: "curlopt_socks5_gssapi_service – SOCKS5 proxy authentication service name"
---

<p>CURLOPT_SOCKS5_GSSAPI_SERVICE – SOCKS5 proxy authentication service name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SOCKS5_GSSAPI_SERVICE,
                          char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated. Use <i>CURLOPT_PROXY_SERVICE_NAME(3)</i> instead.</p>
<p>Pass a char pointer as parameter to a string holding the <i>name</i> of the service. The default service name for a SOCKS5 server is <i>rcmd</i>. This option allows you to change it.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>See above</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;socks5://proxy&quot;);
    curl_easy_setopt(curl, CURLOPT_SOCKS5_GSSAPI_SERVICE, &quot;rcmd-special&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.49.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

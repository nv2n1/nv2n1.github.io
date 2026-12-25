---
title: "curlopt_socks5_gssapi_nec(3)"
name: "curlopt_socks5_gssapi_nec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_socks5_gssapi_nec/"
description: "curlopt_socks5_gssapi_nec – SOCKS proxy GSSAPI negotiation protection"
---

<p>CURLOPT_SOCKS5_GSSAPI_NEC – SOCKS proxy GSSAPI negotiation protection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SOCKS5_GSSAPI_NEC, long nec);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 1 to enable or 0 to disable. As part of the GSSAPI negotiation a protection mode is negotiated. The RFC 1961 says in section 4.3/4.4 it should be protected, but the NEC reference implementation does not. If enabled, this option allows the unprotected exchange of the protection mode negotiation.</p> <h2>DEFAULT</h2>
<p>?</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;socks5://proxy&quot;);
    curl_easy_setopt(curl, CURLOPT_SOCKS5_GSSAPI_NEC, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b>CURLOPT_PROXY_SERVICE_NAME</b>(3)</p>

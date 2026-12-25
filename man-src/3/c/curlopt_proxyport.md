---
title: "curlopt_proxyport(3)"
name: "curlopt_proxyport"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxyport/"
description: "curlopt_proxyport – port number the proxy listens on"
---

<p>CURLOPT_PROXYPORT – port number the proxy listens on</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYPORT, long port);</code></pre><h2>DESCRIPTION</h2>
<p>We discourage use of this option.</p>
<p>Pass a long with this option to set the proxy port to connect to unless it is specified in the proxy string <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i> or uses 443 for https proxies and 1080 for all others as default.</p>
<p>Disabling this option, setting it to zero, makes it not specified which makes libcurl use the default proxy port number or the port number specified in the proxy URL string.</p>
<p>While this accepts a 'long', the port number is 16-bit so it cannot be larger than 65535.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;localhost&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYPORT, 8080L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRIMARY_PORT</b>(3), <b><a href="/docs/linux/man/3-curlopt_port/">CURLOPT_PORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

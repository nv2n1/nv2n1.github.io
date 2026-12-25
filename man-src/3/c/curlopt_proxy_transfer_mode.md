---
title: "curlopt_proxy_transfer_mode(3)"
name: "curlopt_proxy_transfer_mode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_transfer_mode/"
description: "curlopt_proxy_transfer_mode – append FTP transfer mode to URL for proxy"
---

<p>CURLOPT_PROXY_TRANSFER_MODE – append FTP transfer mode to URL for proxy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_TRANSFER_MODE,
                          long enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If the value is set to 1 (one), it tells libcurl to set the transfer mode (binary or ASCII) for FTP transfers done via an HTTP proxy, by appending ;type=a or ;type=i to the URL. Without this setting, or it being set to 0 (zero, the default), <i><a href="/docs/linux/man/3-curlopt_transfertext/">CURLOPT_TRANSFERTEXT</a>(3)</i> has no effect when doing FTP via a proxy. Beware that not all proxies support this feature.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;ftp://example.com/old-server/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://localhost:80&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_TRANSFER_MODE, 1L);
    curl_easy_setopt(curl, CURLOPT_TRANSFERTEXT, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_crlf/">CURLOPT_CRLF</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_transfertext/">CURLOPT_TRANSFERTEXT</a></b>(3)</p>

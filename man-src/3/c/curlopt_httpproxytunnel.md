---
title: "curlopt_httpproxytunnel(3)"
name: "curlopt_httpproxytunnel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_httpproxytunnel/"
description: "curlopt_httpproxytunnel – tunnel through HTTP proxy"
---

<p>CURLOPT_HTTPPROXYTUNNEL – tunnel through HTTP proxy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTPPROXYTUNNEL, long tunnel);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <b>tunnel</b> parameter to 1L to make libcurl tunnel all operations through the HTTP proxy (set with <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i>). There is a big difference between using a proxy and to tunnel through it.</p>
<p>Tunneling means that an HTTP CONNECT request is sent to the proxy, asking it to connect to a remote host on a specific port number and then the traffic is passed through the proxy. Proxies tend to white-list specific port numbers it allows CONNECT requests to and often only port 80 and 443 are allowed.</p>
<p>To suppress proxy CONNECT response headers from user callbacks use <i>CURLOPT_SUPPRESS_CONNECT_HEADERS(3)</i>.</p>
<p>HTTP proxies can generally only speak HTTP (for obvious reasons), which makes libcurl convert non-HTTP requests to HTTP when using an HTTP proxy without this tunnel option set. For example, asking for an FTP URL and specifying an HTTP proxy makes libcurl send an FTP URL in an HTTP GET request to the proxy. By instead tunneling through the proxy, you avoid that conversion (that rarely works through the proxy anyway).</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://127.0.0.1:80&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTPPROXYTUNNEL, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

---
title: "curlopt_connect_only(3)"
name: "curlopt_connect_only"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_connect_only/"
description: "curlopt_connect_only – stop when connected to target server"
---

<p>CURLOPT_CONNECT_ONLY – stop when connected to target server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CONNECT_ONLY, long only);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If the parameter equals 1, it tells the library to perform all the required proxy authentication and connection setup, but no data transfer, and then return.</p>
<p>The option can be used to test a connection to a server, but is more useful when used with the <i>CURLINFO_ACTIVESOCKET(3)</i> option to <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> as the library can set up the connection and then the application can obtain the most recently used socket for special data transfers.</p>
<p>This option can be set to '2' and if WebSocket is used, libcurl performs the request and reads all response headers before handing over control to the application. For other protocols the behavior of '2' is undefined.</p>
<p>Transfers marked connect only do not reuse any existing connections and connections marked connect only are not allowed to get reused.</p>
<p>If the connect only transfer is done using the multi interface, the particular easy handle must remain added to the multi handle for as long as the application wants to use it. Once it has been removed with <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i>, <i><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a>(3)</i> and <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> do not function.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_CONNECT_ONLY, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      /* only connected */
    }
  }
}</pre> <h2>HISTORY</h2>
<p>WS and WSS support added in 7.86.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a></b>(3)</p>

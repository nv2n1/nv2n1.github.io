---
title: "CURLINFO_ACTIVESOCKET(3)"
name: "curlinfo_activesocket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_activesocket/"
description: "CURLINFO_ACTIVESOCKET – active socket"
---

<p>CURLINFO_ACTIVESOCKET – active socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_ACTIVESOCKET,
                           curl_socket_t *socket);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_socket_t to receive the most recently active socket used for the transfer connection by this curl session. If the socket is no longer valid, <i>CURL_SOCKET_BAD</i> is returned. When you are finished working with the socket, you must call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> as usual on the easy handle and let libcurl close the socket and cleanup other resources associated with the handle. This option returns the active socket only after the transfer is complete, and is typically used in combination with <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i>, which skips the transfer phase.</p>
<p><i>CURLINFO_ACTIVESOCKET(3)</i> was added as a replacement for <i>CURLINFO_LASTSOCKET(3)</i> since that one is not working on all platforms.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_socket_t sockfd;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Do not do the transfer - only connect to host */
    curl_easy_setopt(curl, CURLOPT_CONNECT_ONLY, 1L);
    result = curl_easy_perform(curl);
    if(result != CURLE_OK) {
      printf(&quot;Error: %s\n&quot;, curl_easy_strerror(result));
      curl_easy_cleanup(curl);
      return 1;
    }
    /* Extract the socket from the curl handle */
    result = curl_easy_getinfo(curl, CURLINFO_ACTIVESOCKET, &amp;sockfd);
    if(!result &amp;&amp; sockfd != CURL_SOCKET_BAD) {
      /* operate on sockfd */
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.45.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_LASTSOCKET</b>(3), <b><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

---
title: "CURLINFO_LASTSOCKET(3)"
name: "curlinfo_lastsocket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_lastsocket/"
description: "CURLINFO_LASTSOCKET – last socket used"
---

<p>CURLINFO_LASTSOCKET – last socket used</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_LASTSOCKET, long *socket);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated. Use <i>CURLINFO_ACTIVESOCKET(3)</i> instead.</p>
<p>Pass a pointer to a long to receive the last socket used by this curl session. If the socket is no longer valid, -1 is returned. When you finish working with the socket, you must call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> as usual and let libcurl close the socket and cleanup other resources associated with the handle. This is typically used in combination with <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i>.</p>
<p>NOTE: this API is deprecated since it is not working on win64 where the SOCKET type is 64 bits large while its 'long' is 32 bits. Use the <i>CURLINFO_ACTIVESOCKET(3)</i> instead, if possible.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    long sockfd; /* does not work on win64 */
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
    result = curl_easy_getinfo(curl, CURLINFO_LASTSOCKET, &amp;sockfd);
    if(!result &amp;&amp; sockfd != -1) {
      /* operate on sockfd */
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.45.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_ACTIVESOCKET</b>(3), <b><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

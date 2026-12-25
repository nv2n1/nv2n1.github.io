---

title: "curl_easy_recv(3)"
name: "curl_easy_recv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_recv/"
description: "curl_easy_recv – receives raw data on an \"easy\" connection"
---

<p>curl_easy_recv – receives raw data on an &quot;easy&quot; connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_recv(CURL *curl, void *buffer, size_t buflen, size_t *n);</code></pre><h2>DESCRIPTION</h2>
<p>This function receives raw data from the established connection. You may use it together with <i><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a>(3)</i> to implement custom protocols using libcurl. This functionality can be particularly useful if you use proxies and/or SSL encryption: libcurl takes care of proxy negotiation and connection setup.</p>
<p><b>buffer</b> is a pointer to your buffer memory that gets populated by the received data. <b>buflen</b> is the maximum amount of data you can get in that buffer. The variable <b>n</b> points to receives the number of received bytes.</p>
<p>To establish the connection, set <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i> option before calling <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>. Note that <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> does not work on connections that were created without this option.</p>
<p>The call returns <b>CURLE_AGAIN</b> if there is no data to read - the socket is used in non-blocking mode internally. When <b>CURLE_AGAIN</b> is returned, use your operating system facilities like <i><a href="/docs/linux/man/2-select/">select</a>(2)</i> to wait for data. The socket may be obtained using <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> with <i>CURLINFO_ACTIVESOCKET(3)</i>.</p>
<p>Wait on the socket only if <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> returns <b>CURLE_AGAIN</b>. The reason for this is libcurl or the SSL library may internally cache some data, therefore you should call <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> until all data is read which would include any cached data.</p>
<p>Furthermore if you wait on the socket and it tells you there is data to read, <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> may return <b>CURLE_AGAIN</b> if the only data that was read was for internal SSL processing, and no other data is available.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Do not do the transfer - only connect to host */
    curl_easy_setopt(curl, CURLOPT_CONNECT_ONLY, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      char buf[256];
      size_t nread;
      curl_socket_t sockfd;
      /* Extract the socket from the curl handle - we need it for waiting. */
      result = curl_easy_getinfo(curl, CURLINFO_ACTIVESOCKET, &amp;sockfd);
      /* read data */
      result = curl_easy_recv(curl, buf, sizeof(buf), &amp;nread);
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.2</p> <h2>RETURN VALUE</h2>
<p>On success, returns <b>CURLE_OK</b>, stores the received data into <b>buffer</b>, and the number of bytes it actually read into <b>*n</b>.</p>
<p>On failure, returns the appropriate error code.</p>
<p>The function may return <b>CURLE_AGAIN</b>. In this case, use your operating system facilities to wait until data can be read, and retry.</p>
<p>Reading exactly 0 bytes indicates a closed connection.</p>
<p>If there is no socket available to use from the previous transfer, this function returns <b>CURLE_UNSUPPORTED_PROTOCOL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

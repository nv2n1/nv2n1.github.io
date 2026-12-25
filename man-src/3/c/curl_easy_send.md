---

title: "curl_easy_send(3)"
name: "curl_easy_send"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_send/"
description: "curl_easy_send – sends raw data over an \"easy\" connection"
---

<p>curl_easy_send – sends raw data over an &quot;easy&quot; connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_send(CURL *curl, const void *buffer,
                        size_t buflen, size_t *n);</code></pre><h2>DESCRIPTION</h2>
<p>This function sends arbitrary data over the established connection. You may use it together with <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> to implement custom protocols using libcurl. This functionality can be particularly useful if you use proxies and/or SSL encryption: libcurl takes care of proxy negotiation and connection setup.</p>
<p><b>buffer</b> is a pointer to the data of length <b>buflen</b> that you want sent. The variable <b>n</b> points to receives the number of sent bytes.</p>
<p>To establish the connection, set <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i> option before calling <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>. Note that <i><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a>(3)</i> does not work on connections that were created without this option.</p>
<p>The call returns <b>CURLE_AGAIN</b> if it is not possible to send data right now - the socket is used in non-blocking mode internally. When <b>CURLE_AGAIN</b> is returned, use your operating system facilities like <i><a href="/docs/linux/man/2-select/">select</a>(2)</i> to wait until the socket is writable. The socket may be obtained using <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> with <i>CURLINFO_ACTIVESOCKET(3)</i>.</p>
<p>Furthermore if you wait on the socket and it tells you it is writable, <i><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a>(3)</i> may return <b>CURLE_AGAIN</b> if the only data that was sent was for internal SSL processing, and no other data could be sent.</p> <h2>PROTOCOLS</h2>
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
      curl_socket_t sockfd;
      size_t sent;
      /* Extract the socket from the curl handle - we need it for waiting. */
      result = curl_easy_getinfo(curl, CURLINFO_ACTIVESOCKET, &amp;sockfd);
      /* send data */
      result = curl_easy_send(curl, &quot;hello&quot;, 5, &amp;sent);
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.2</p> <h2>RETURN VALUE</h2>
<p>On success, returns <b>CURLE_OK</b> and stores the number of bytes actually sent into <b>*n</b>. Note that this may be less than the amount you wanted to send.</p>
<p>On failure, returns the appropriate error code.</p>
<p>This function may return <b>CURLE_AGAIN</b>. In this case, use your operating system facilities to wait until the socket is writable, and retry.</p>
<p>If there is no socket available to use from the previous transfer, this function returns <b>CURLE_UNSUPPORTED_PROTOCOL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

---
title: "curl_ws_recv(3)"
name: "curl_ws_recv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_ws_recv/"
description: "curl_ws_recv – receive WebSocket data"
---

<p>curl_ws_recv – receive WebSocket data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_ws_recv(CURL *curl, void *buffer, size_t buflen,
                      size_t *recv, const struct curl_ws_frame **meta);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves as much as possible of a received WebSocket frame into the <i>buffer</i>, but not more than <i>buflen</i> bytes. <i>recv</i> is set to the number of bytes actually stored.</p>
<p>If the function call is successful, the <i>meta</i> pointer gets set to point to a <i>const struct curl_ws_frame</i> that contains information about the received data. That struct must not be freed and its contents must not be relied upon anymore once another WebSocket function is called. See <i>curl_ws_meta(3)</i> for more details on that struct.</p>
<p>The application must check <i>meta-&gt;bytesleft</i> to determine whether the complete frame has been received. If more payload is pending, the application must call this function again with an updated <i>buffer</i> and <i>buflen</i> to resume receiving. This may for example happen when the data does not fit into the provided buffer or when not all frame data has been delivered over the network yet.</p>
<p>If the application wants to read the metadata without consuming any payload, it may call this function with a <i>buflen</i> of zero. Setting <i>buffer</i> to a NULL pointer is permitted in this case. Note that frames without payload are consumed by this action.</p>
<p>If the received message consists of multiple fragments, the <i>CURLWS_CONT</i> bit is set in all frames except the final one. The appropriate <i>CURLWS_TEXT</i> or <i>CURLWS_BINARY</i> flag is set in every frame, regardless whether it is the first fragment, an intermediate fragment or the final fragment. The application is responsible for reassembling fragmented messages. Special care must be taken to correctly handle control frames (i.e. CLOSE, PING and PONG) arriving in between consecutive fragments of a fragmented TEXT or BINARY message. See <i>curl_ws_meta(3)</i> for more details on <i>CURLWS_CONT</i>.</p>
<p>The WebSocket protocol consists of <i>messages</i> that can be delivered over the wire as one or more <i>frames</i> - but since a frame can be too large to buffer in memory, libcurl may need to deliver partial frames to the application. Fragments, or chunks, of frames.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ws only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  char buffer[256];
  size_t offset = 0;
  CURLcode result = CURLE_OK;
  CURL *curl = curl_easy_init();
  curl_easy_setopt(curl, CURLOPT_URL, &quot;wss://example.com/&quot;);
  curl_easy_setopt(curl, CURLOPT_CONNECT_ONLY, 2L);
  /* start HTTPS connection and upgrade to WSS, then return control */
  curl_easy_perform(curl);
  /* Note: This example neglects fragmented messages.
     (CURLWS_CONT bit) A real application must handle them
     appropriately. */
  while(!result) {
    size_t recv;
    const struct curl_ws_frame *meta;
    result = curl_ws_recv(curl, buffer + offset,
                          sizeof(buffer) - offset, &amp;recv,
                          &amp;meta);
    offset += recv;
    if(result == CURLE_OK) {
      if(meta-&gt;bytesleft == 0)
        break; /* finished receiving */
      if(meta-&gt;bytesleft &gt; (curl_off_t)(sizeof(buffer) - offset))
        result = CURLE_TOO_LARGE;
    }
    if(result == CURLE_AGAIN)
      /* in real application: wait for socket here, e.g. using select() */
      result = CURLE_OK;
  }
  curl_easy_cleanup(curl);
  return (int)result;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.86.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p>
<p>Returns <b>CURLE_GOT_NOTHING</b> if the associated connection is closed.</p>
<p>Instead of blocking, the function returns <b>CURLE_AGAIN</b>. The correct behavior is then to wait for the socket to signal readability before calling this function again.</p>
<p>Any other non-zero return value indicates an error. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions.</p>
<p>Returns <b>CURLE_GOT_NOTHING</b> if the associated connection is closed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b>curl_ws_send</b>(3), <b>libcurl-ws</b>(3)</p>

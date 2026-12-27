---
title: "curl_ws_send(3)"
name: "curl_ws_send"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_ws_send/"
description: "curl_ws_send – send WebSocket data"
---

<p>curl_ws_send – send WebSocket data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_ws_send(CURL *curl, const void *buffer, size_t buflen,
                      size_t *sent, curl_off_t fragsize,
                      unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>Send the specific message chunk over an established WebSocket connection. <i>buffer</i> must point to a valid memory location containing (at least) <i>buflen</i> bytes of payload memory.</p>
<p><i>sent</i> is set to the number of payload bytes actually sent. If the return value is <b>CURLE_OK</b> but <i>sent</i> is less than the given <i>buflen</i>, libcurl was unable to consume the complete payload in a single call. In this case the application must call this function again until all payload is processed. <i>buffer</i> and <i>buflen</i> must be updated on every following invocation to only point to the remaining piece of the payload.</p>
<p><i>fragsize</i> should always be set to zero unless a (huge) frame shall be sent using multiple calls with partial content per call explicitly. In that case you must set the <i>CURLWS_OFFSET</i> bit and set the <i>fragsize</i> as documented in the section on <i>CURLWS_OFFSET</i> below.</p>
<p><i>flags</i> must contain at least one flag indicating the type of the message. To send a fragmented message consisting of multiple frames, additionally set the <i>CURLWS_CONT</i> bit in all frames except the final one. The appropriate message type bit should be set in every frame of a fragmented message without exemption. Omitting the message type for continuation frames of a fragmented message is only supported for backwards compatibility and highly discouraged.</p>
<p>For more details on the supported flags see below and in <i>curl_ws_meta(3)</i>.</p>
<p>If <i>CURLWS_RAW_MODE</i> is enabled in <i>CURLOPT_WS_OPTIONS(3)</i>, the <i>flags</i> argument should be set to 0.</p>
<p>Warning: while it is possible to invoke this function from a callback, such a call is blocking in this situation, e.g. only returns after all data has been sent or an error is encountered.</p> <h2>FLAGS</h2>
<p>Supports all flags documented in <i>curl_ws_meta(3)</i> and additionally the following flags.</p>
<dl> 
<dt>CURLWS_OFFSET</dt> 
<dd>The provided data is only a partial frame and there is more coming in a following call to <i>curl_ws_send()</i>. When sending only a piece of the frame like this, the <i>fragsize</i> must be provided with the total expected frame size in the first call and must be zero in all subsequent calls.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects ws only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;string.h&gt; /* for strlen */
int main(void)
{
  const char *buffer = &quot;PAYLOAD&quot;;
  size_t offset = 0;
  CURLcode result = CURLE_OK;
  CURL *curl = curl_easy_init();
  curl_easy_setopt(curl, CURLOPT_URL, &quot;wss://example.com/&quot;);
  curl_easy_setopt(curl, CURLOPT_CONNECT_ONLY, 2L);
  /* start HTTPS connection and upgrade to WSS, then return control */
  curl_easy_perform(curl);
  while(!result) {
    size_t sent;
    result = curl_ws_send(curl, buffer + offset,
                          strlen(buffer) - offset, &amp;sent,
                          0, CURLWS_TEXT);
    offset += sent;
    if(result == CURLE_OK) {
      if(offset == strlen(buffer))
        break; /* finished sending */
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
<p>Instead of blocking, the function returns <b>CURLE_AGAIN</b>. The correct behavior is then to wait for the socket to signal readability before calling this function again.</p>
<p>Any other non-zero return value indicates an error. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b>curl_ws_recv</b>(3), <b>curl_ws_start_frame</b>(3), <b>libcurl-ws</b>(3)</p>

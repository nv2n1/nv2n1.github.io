---
title: "CURLOPT_WS_OPTIONS(3)"
name: "curlopt_ws_options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ws_options/"
description: "CURLOPT_WS_OPTIONS – WebSocket behavior options"
---

<p>CURLOPT_WS_OPTIONS – WebSocket behavior options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_WS_OPTIONS, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long with a bitmask to tell libcurl about specific WebSocket behaviors.</p>
<p>To detach a WebSocket connection and use the <i>curl_ws_send(3)</i> and <i>curl_ws_recv(3)</i> functions after the HTTP upgrade procedure, set the <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i> option to 2L.</p>
<p>Available bits in the bitmask</p>
<dl> 
<dt>CURLWS_RAW_MODE (1)</dt> 
<dd>Deliver &quot;raw&quot; WebSocket traffic to the <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> callback. Read &quot;raw&quot; WebSocket traffic from the <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> callback. <p>In raw mode, libcurl does not handle pings or any other frame for the application.</p> </dd> 
<dt>CURLWS_NOAUTOPONG (2)</dt> 
<dd>Disable the automatic reply to PING messages. This means users must send a PONG message with <i>curl_ws_send(3)</i>. This feature is added with version 8.14.0.</dd>
</dl> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ws only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ws://example.com/&quot;);
    /* tell curl we deal with all the WebSocket logic ourselves */
    curl_easy_setopt(curl, CURLOPT_WS_OPTIONS, CURLWS_RAW_MODE);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLWS_RAW_MODE</b> and <b>CURLWS_NOAUTOPONG</b> macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.86.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a></b>(3), <b>curl_ws_recv</b>(3), <b>curl_ws_send</b>(3)</p>

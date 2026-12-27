---
title: "curl_ws_start_frame(3)"
name: "curl_ws_start_frame"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_ws_start_frame/"
description: "curl_ws_start_frame – start a new WebSocket frame"
---

<p>curl_ws_start_frame – start a new WebSocket frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_ws_start_frame(CURL *curl,
                             unsigned int flags,
                             curl_off_t frame_len);</code></pre><h2>DESCRIPTION</h2>
<p>Add the WebSocket frame header for the given flags and length to the transfers send buffer for WebSocket encoded data. Intended for use in a <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> callback.</p>
<p>When using a <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> in a WebSocket transfer, any data returned by that function is sent as a <i>CURLWS_BINARY</i> frame with the length being the amount of data read.</p>
<p>To send larger frames or frames of a different type, call curl_ws_start_frame() from within the read function and then return the data belonging to the frame.</p>
<p>The function fails, if a previous frame has not been completely read yet. Also it fails in <i>CURLWS_RAW_MODE</i>.</p>
<p>The read function in libcurl usually treats a return value of 0 as the end of file indication and stops any further reads. This would prevent sending WebSocket frames of length 0.</p>
<p>If the read function calls <i>curl_ws_start_frame()</i>, a return value of 0 is <i>not</i> treated as an end of file and libcurl calls the read function again.</p> <h2>FLAGS</h2>
<p>Supports all flags documented in <i>curl_ws_meta(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ws only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;string.h&gt; /* for strlen */
struct read_ctx {
  CURL *easy;
  char *message;
  size_t msg_len;
  size_t nsent;
};
static size_t readcb(char *buf, size_t nitems, size_t buflen, void *p)
{
  struct read_ctx *ctx = p;
  size_t len = nitems * buflen;
  size_t left = ctx-&gt;msg_len - ctx-&gt;nsent;
  if(!ctx-&gt;nsent) {
    CURLcode result;
    /* Want to send TEXT frame. */
    result = curl_ws_start_frame(ctx-&gt;easy, CURLWS_TEXT,
                                 (curl_off_t)ctx-&gt;msg_len);
    if(result != CURLE_OK) {
      fprintf(stderr, &quot;error starting frame: %d\n&quot;, result);
      return CURL_READFUNC_ABORT;
    }
  }
  if(left) {
    if(left &lt; len)
      len = left;
    memcpy(buf, ctx-&gt;message + ctx-&gt;nsent, len);
    ctx-&gt;nsent += len;
    return len;
  }
  return 0;
}
int main(void)
{
  CURL *easy;
  struct read_ctx rctx;
  CURLcode result;
  easy = curl_easy_init();
  if(!easy)
    return 1;
  curl_easy_setopt(easy, CURLOPT_URL, &quot;wss://example.com&quot;);
  curl_easy_setopt(easy, CURLOPT_READFUNCTION, readcb);
  /* tell curl that we want to send the payload */
  memset(&amp;rctx, 0, sizeof(rctx));
  rctx.easy = easy;
  rctx.message = &quot;Hello, friend!&quot;;
  rctx.msg_len = strlen(rctx.message);
  curl_easy_setopt(easy, CURLOPT_READDATA, &amp;rctx);
  curl_easy_setopt(easy, CURLOPT_UPLOAD, 1L);
  /* Perform the request, result gets the return code */
  result = curl_easy_perform(easy);
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, &quot;curl_easy_perform() failed: %s\n&quot;,
            curl_easy_strerror(result));
  /* always cleanup */
  curl_easy_cleanup(easy);
  return 0;
}
</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.16.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p>
<p>Instead of blocking, the function returns <b>CURLE_AGAIN</b>. The correct behavior is then to wait for the socket to signal readability before calling this function again.</p>
<p>Any other non-zero return value indicates an error. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b>curl_ws_recv</b>(3), <b>libcurl-ws</b>(3)</p>

---
title: "curl_ws_meta(3)"
name: "curl_ws_meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_ws_meta/"
description: "curl_ws_meta – meta data WebSocket information"
---

<p>curl_ws_meta – meta data WebSocket information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const struct curl_ws_frame *curl_ws_meta(CURL *curl);</code></pre><h2>DESCRIPTION</h2>
<p>When the write callback (<i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>) is invoked on received WebSocket traffic, <i>curl_ws_meta(3)</i> can be called from within the callback to provide additional information about the current frame.</p>
<p>This function only works from within the callback, and only when receiving WebSocket data.</p>
<p>This function requires an easy handle as input argument for libcurl to know what transfer the question is about, but as there is no such pointer provided to the callback by libcurl itself, applications that want to use <i>curl_ws_meta(3)</i> need to pass it on to the callback on its own.</p> <h2>struct curl_ws_frame</h2>
<pre>struct curl_ws_frame {
  int age;
  int flags;
  curl_off_t offset;
  curl_off_t bytesleft;
  size_t len;
};</pre>
<dl> 
<dt>age</dt> 
<dd>This field specify the age of this struct. It is always zero for now.</dd> 
<dt>flags</dt> 
<dd>This is a bitmask with individual bits set that describes the WebSocket data. See the list below.</dd> 
<dt>offset</dt> 
<dd>When this chunk is a continuation of frame data already delivered, this is the offset into the final frame data where this piece belongs to.</dd> 
<dt>bytesleft</dt> 
<dd>If this is not a complete fragment, the <i>bytesleft</i> field informs about how many additional bytes are expected to arrive before this fragment is complete.</dd> 
<dt>len</dt> 
<dd>The length of the current data chunk.</dd>
</dl> <h2>FLAGS</h2>
<p>The <i>message type</i> flags (CURLWS_TEXT/BINARY/CLOSE/PING/PONG) are mutually exclusive.</p>
<dl> 
<dt>CURLWS_TEXT</dt> 
<dd>This is a message with text data. Note that this makes a difference to WebSocket but libcurl itself does not make any verification of the content or precautions that you actually receive valid UTF-8 content.</dd> 
<dt>CURLWS_BINARY</dt> 
<dd>This is a message with binary data.</dd> 
<dt>CURLWS_CLOSE</dt> 
<dd>This is a close message. No more data follows. <p>It may contain a 2-byte unsigned integer in network byte order that indicates the close reason and may additionally contain up to 123 bytes of further textual payload for a total of at most 125 bytes. libcurl does not verify that the textual description is valid UTF-8.</p> </dd> 
<dt>CURLWS_PING</dt> 
<dd>This is a ping message. It may contain up to 125 bytes of payload text. libcurl does not verify that the payload is valid UTF-8. <p>Upon receiving a ping message, libcurl automatically responds with a pong message unless the <b>CURLWS_NOAUTOPONG</b> or <b>CURLWS_RAW_MODE</b> bit of <i>CURLOPT_WS_OPTIONS(3)</i> is set.</p> </dd> 
<dt>CURLWS_PONG</dt> 
<dd>This is a pong message. It may contain up to 125 bytes of payload text. libcurl does not verify that the payload is valid UTF-8.</dd> 
<dt>CURLWS_CONT</dt> 
<dd>Can only occur in conjunction with CURLWS_TEXT or CURLWS_BINARY. <p>This is not the final fragment of the message, it implies that there is another fragment coming as part of the same message. The application must reassemble the fragments to receive the complete message.</p> <p>Only a single fragmented message can be transmitted at a time, but it may be interrupted by CURLWS_CLOSE, CURLWS_PING or CURLWS_PONG frames.</p> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects ws only</p> <h2>EXAMPLE</h2>
<pre>/* we pass a pointer to this struct to the callback */
struct customdata {
  CURL *easy;
  void *ptr;
};
static size_t writecb(char *buffer, size_t size, size_t nitems, void *p)
{
  struct customdata *c = (struct customdata *)p;
  const struct curl_ws_frame *m = curl_ws_meta(c-&gt;easy);
  printf(&quot;flags: %x\n&quot;, m-&gt;flags);
  return 0;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct customdata custom;
    custom.easy = curl;
    custom.ptr = NULL;
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, writecb);
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, &amp;custom);
    curl_easy_perform(curl);
  }
  return 0;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.86.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to a <i>curl_ws_frame</i> struct with read-only information that is valid for this specific callback invocation. If it cannot return this information, or if the function is called in the wrong context, it returns NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b>curl_ws_recv</b>(3), <b>curl_ws_send</b>(3), <b>libcurl-ws</b>(3)</p>

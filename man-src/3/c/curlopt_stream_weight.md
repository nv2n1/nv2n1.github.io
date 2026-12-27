---
title: "CURLOPT_STREAM_WEIGHT(3)"
name: "curlopt_stream_weight"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_stream_weight/"
description: "CURLOPT_STREAM_WEIGHT – numerical stream weight"
---

<p>CURLOPT_STREAM_WEIGHT – numerical stream weight</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_STREAM_WEIGHT, long weight);</code></pre><h2>DESCRIPTION</h2>
<p>Set the long <i>weight</i> to a number between 1 and 256.</p>
<p>When using HTTP/2, this option sets the individual weight for this particular stream used by the easy <i>handle</i>. Setting and using weights only makes sense and is only usable when doing multiple streams over the same connections, which thus implies that you use <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i>.</p>
<p>This option can be set during transfer and causes the updated weight info get sent to the server the next time an HTTP/2 frame is sent to the server.</p>
<p>See section 5.3 of RFC 7540 for protocol details.</p>
<p>Streams with the same parent should be allocated resources proportionally based on their weight. If you have two streams going, stream A with weight 16 and stream B with weight 32, stream B gets two thirds (32/48) of the available bandwidth (assuming the server can send off the data equally for both streams).</p> <h2>DEFAULT</h2>
<p>16</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  CURL *curl2 = curl_easy_init(); /* a second handle */
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/one&quot;);
    curl_easy_setopt(curl, CURLOPT_STREAM_WEIGHT, 10L);
    /* the second has twice the weight */
    curl_easy_setopt(curl2, CURLOPT_URL, &quot;https://example.com/two&quot;);
    curl_easy_setopt(curl2, CURLOPT_STREAM_WEIGHT, 20L);
    /* then add both to a multi handle and transfer them */
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.46.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b>CURLOPT_PIPEWAIT</b>(3), <b>CURLOPT_STREAM_DEPENDS</b>(3), <b>CURLOPT_STREAM_DEPENDS_E</b>(3)</p>

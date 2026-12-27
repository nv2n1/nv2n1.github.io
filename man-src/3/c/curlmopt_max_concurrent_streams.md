---
title: "CURLMOPT_MAX_CONCURRENT_STREAMS(3)"
name: "curlmopt_max_concurrent_streams"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_max_concurrent_streams/"
description: "CURLMOPT_MAX_CONCURRENT_STREAMS – max concurrent streams for http2"
---

<p>CURLMOPT_MAX_CONCURRENT_STREAMS – max concurrent streams for http2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_MAX_CONCURRENT_STREAMS,
                            long max);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long indicating the <b>max</b>. The set number is used as the maximum number of concurrent streams libcurl should support on connections done using HTTP/2 or HTTP/3.</p>
<p>Valid values range from 1 to 2147483647 (2^31 - 1) and defaults to 100. The value passed here would be honored based on other system resources properties.</p> <h2>DEFAULT</h2>
<p>100</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* max concurrent streams 200 */
  curl_multi_setopt(m, CURLMOPT_MAX_CONCURRENT_STREAMS, 200L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.67.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a></b>(3)</p>

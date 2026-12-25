---
title: "curlmopt_pipelining(3)"
name: "curlmopt_pipelining"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_pipelining/"
description: "curlmopt_pipelining – enable HTTP multiplexing"
---

<p>CURLMOPT_PIPELINING – enable HTTP multiplexing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_PIPELINING, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in the correct value in the <b>bitmask</b> parameter to instruct libcurl to enable multiplexing for this multi handle.</p>
<p>With multiplexing enabled, libcurl attempts to do multiple transfers over the same connection when doing parallel transfers to the same hosts.</p>
<dl> 
<dt>CURLPIPE_NOTHING (0)</dt> 
<dd>Make no attempts at multiplexing.</dd> 
<dt>CURLPIPE_HTTP1 (1)</dt> 
<dd>This bit is deprecated and has no effect since version 7.62.0.</dd> 
<dt>CURLPIPE_MULTIPLEX (2)</dt> 
<dd>If this bit is set, libcurl tries to multiplex the new transfer over an existing connection if possible. This requires HTTP/2 or HTTP/3.</dd>
</dl> <h2>DEFAULT</h2>
<p><b>CURLPIPE_MULTIPLEX</b></p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* try HTTP/2 multiplexing */
  curl_multi_setopt(m, CURLMOPT_PIPELINING, CURLPIPE_MULTIPLEX);
}</pre> <h2>HISTORY</h2>
<p>The multiplex support bit was added in 7.43.0. HTTP/1 Pipelining support was disabled in 7.62.0.</p>
<p>Since 7.62.0, <b>CURLPIPE_MULTIPLEX</b> is enabled by default.</p>
<p>Before that, default was <b>CURLPIPE_NOTHING</b>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_chunk_length_penalty_size/">CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_content_length_penalty_size/">CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_pipelining_site_bl/">CURLMOPT_PIPELINING_SITE_BL</a></b>(3)</p>

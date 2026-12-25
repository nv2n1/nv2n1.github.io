---
title: "curlmopt_chunk_length_penalty_size(3)"
name: "curlmopt_chunk_length_penalty_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_chunk_length_penalty_size/"
description: "curlmopt_chunk_length_penalty_size – chunk length threshold for pipelining"
---

<p>CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE – chunk length threshold for pipelining</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE,
                            long size);</code></pre><h2>DESCRIPTION</h2>
<p>No function since pipelining was removed in 7.62.0.</p>
<p>Pass a long with a <b>size</b> in bytes. If a transfer in a pipeline is currently processing a chunked (Transfer-encoding: chunked) request with a current chunk length larger than <i><a href="/docs/linux/man/3-curlmopt_chunk_length_penalty_size/">CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</a>(3)</i>, that pipeline is not considered for additional requests, even if it is shorter than <i><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>0, which means that penalization is inactive.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  long maxchunk = 10000;
  curl_multi_setopt(m, CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE, maxchunk);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.30.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_content_length_penalty_size/">CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3)</p>

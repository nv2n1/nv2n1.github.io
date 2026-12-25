---
title: "curlmopt_max_pipeline_length(3)"
name: "curlmopt_max_pipeline_length"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_max_pipeline_length/"
description: "curlmopt_max_pipeline_length – maximum number of requests in a pipeline"
---

<p>CURLMOPT_MAX_PIPELINE_LENGTH – maximum number of requests in a pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_MAX_PIPELINE_LENGTH,
                            long max);</code></pre><h2>DESCRIPTION</h2>
<p>No function since pipelining was removed in 7.62.0.</p>
<p>Pass a long. The set <b>max</b> number is used as the maximum amount of outstanding requests in an HTTP/1.1 pipeline. This option is only used for HTTP/1.1 pipelining, not for HTTP/2 multiplexing.</p>
<p>When this limit is reached, libcurl creates another connection to the same host (see <i><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a>(3)</i>), or queue the request until one</p>
<pre>of the pipelines to the host is ready to accept a request. Thus, the total</pre><p><i><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a>(3)</i>.</p><h2>DEFAULT</h2>
<p>5</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* set a more conservative pipe length */
  curl_multi_setopt(m, CURLMOPT_MAX_PIPELINE_LENGTH, 3L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.30.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3)</p>

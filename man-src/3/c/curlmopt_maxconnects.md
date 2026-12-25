---
title: "curlmopt_maxconnects(3)"
name: "curlmopt_maxconnects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_maxconnects/"
description: "curlmopt_maxconnects – size of connection cache"
---

<p>CURLMOPT_MAXCONNECTS – size of connection cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_MAXCONNECTS, long max);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long indicating the <b>max</b>, the maximum amount of connections that libcurl may keep alive in its connection cache after use. By default libcurl enlarges the size for each added easy handle to make it fit 4 times the number of added easy handles.</p>
<p>By setting this option, you prevent the cache size from growing beyond the limit set by you.</p>
<p>When the cache is full, curl closes the oldest connection present in the cache to prevent the number of connections from increasing.</p>
<p>This option is for the multi handle's use only, when using the easy interface you should instead use the <i><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a>(3)</i> option.</p>
<p>See <i><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a>(3)</i> for limiting the number of active connections.</p>
<p>Changing this value when there are transfers in progress is possible, and the new value is then used the next time checks are performed. Lowering the value does not close down any active transfers, it prevents new ones from being made.</p> <h2>DEFAULT</h2>
<p>See DESCRIPTION</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* only keep 10 connections in the cache */
  curl_multi_setopt(m, CURLMOPT_MAXCONNECTS, 10L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a></b>(3)</p>

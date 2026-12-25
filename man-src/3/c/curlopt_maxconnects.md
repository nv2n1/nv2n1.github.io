---
title: "curlopt_maxconnects(3)"
name: "curlopt_maxconnects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_maxconnects/"
description: "curlopt_maxconnects – maximum connection cache size"
---

<p>CURLOPT_MAXCONNECTS – maximum connection cache size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAXCONNECTS, long amount);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. The set <i>amount</i> is the maximum number of connections that libcurl may keep alive in its connection cache after use. The default is 5, and there is not much point in changing this value unless you are perfectly aware of how this works. This concerns connections using any of the protocols that support persistent connections.</p>
<p>When reaching the maximum limit, curl closes the oldest connection present in the cache to prevent the number of connections from increasing.</p>
<p>If you already have performed transfers with this curl handle, setting a smaller <i><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a>(3)</i> than before may cause open connections to get closed unnecessarily.</p>
<p>If you add this easy handle to a multi handle, this setting is not acknowledged, and you must instead use <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> and the <i><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a>(3)</i> option.</p> <h2>DEFAULT</h2>
<p>5</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* limit the connection cache for this handle to no more than 3 */
    curl_easy_setopt(curl, CURLOPT_MAXCONNECTS, 3L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a></b>(3)</p>

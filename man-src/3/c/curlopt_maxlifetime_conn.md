---
title: "CURLOPT_MAXLIFETIME_CONN(3)"
name: "curlopt_maxlifetime_conn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_maxlifetime_conn/"
description: "CURLOPT_MAXLIFETIME_CONN – max lifetime (since creation) allowed for reusing a connection"
---

<p>CURLOPT_MAXLIFETIME_CONN – max lifetime (since creation) allowed for reusing a connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAXLIFETIME_CONN,
                          long maxlifetime);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter containing <i>maxlifetime</i> - the maximum time in seconds, since the creation of the connection, that you allow an existing connection to have to be considered for reuse for this request.</p>
<p>libcurl features a connection cache that holds previously used connections. When a new request is to be done, libcurl considers any connection that matches for reuse. The <i>CURLOPT_MAXLIFETIME_CONN(3)</i> limit prevents libcurl from trying too old connections for reuse. This can be used for client-side load balancing. If a connection is found in the cache that is older than this set <i>maxlifetime</i>, it is instead marked for closure.</p>
<p>If set to 0, this behavior is disabled: all connections are eligible for reuse.</p> <h2>DEFAULT</h2>
<p>24 hours (since 8.17.0). Before that, the default was 0 seconds (i.e., disabled)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* only allow each connection to be reused for 30 seconds */
    curl_easy_setopt(curl, CURLOPT_MAXLIFETIME_CONN, 30L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.80.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3), <b>CURLOPT_MAXAGE_CONN</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3)</p>

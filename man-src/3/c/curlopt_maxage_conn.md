---
title: "CURLOPT_MAXAGE_CONN(3)"
name: "curlopt_maxage_conn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_maxage_conn/"
description: "CURLOPT_MAXAGE_CONN – max idle time allowed for reusing a connection"
---

<p>CURLOPT_MAXAGE_CONN – max idle time allowed for reusing a connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAXAGE_CONN, long age);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter containing <i>age</i> - the maximum time in seconds allowed for an existing connection to have been idle to be considered for reuse for this request.</p>
<p>The &quot;connection cache&quot; holds previously used connections. When a new request is to be done, libcurl considers any connection that matches for reuse. The <i>CURLOPT_MAXAGE_CONN(3)</i> limit prevents libcurl from trying too old connections for reuse, since old connections have a higher risk of not working and thus trying them is a performance loss and sometimes service loss due to the difficulties to figure out the situation. If a connection is found in the cache that is older than this set <i>age</i>, it is closed instead.</p> <h2>DEFAULT</h2>
<p>118 seconds</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* only allow 30 seconds idle time */
    curl_easy_setopt(curl, CURLOPT_MAXAGE_CONN, 30L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.65.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3), <b>CURLOPT_MAXLIFETIME_CONN</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3)</p>

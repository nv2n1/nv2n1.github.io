---
title: "curlopt_forbid_reuse(3)"
name: "curlopt_forbid_reuse"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_forbid_reuse/"
description: "curlopt_forbid_reuse – make connection get closed at once after use"
---

<p>CURLOPT_FORBID_REUSE – make connection get closed at once after use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FORBID_REUSE, long close);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. Set <i>close</i> to 1 to make libcurl explicitly close the connection when done with the transfer. Normally, libcurl keeps all connections alive when done with one transfer in case a succeeding one follows that can reuse them. This option should be used with caution and only if you understand what it does as it can seriously impact performance.</p>
<p>Set to 0 to have libcurl keep the connection open for possible later reuse (default behavior).</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    CURLcode result2;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_FORBID_REUSE, 1L);
    result = curl_easy_perform(curl);
    /* this second transfer may not reuse the same connection */
    result2 = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_NETWORK_CHANGED</b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a></b>(3), <b>CURLOPT_MAXLIFETIME_CONN</b>(3)</p>

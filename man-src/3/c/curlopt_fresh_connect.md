---
title: "curlopt_fresh_connect(3)"
name: "curlopt_fresh_connect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_fresh_connect/"
description: "curlopt_fresh_connect – force a new connection to be used"
---

<p>CURLOPT_FRESH_CONNECT – force a new connection to be used</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FRESH_CONNECT, long fresh);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. Set to 1 to make the next transfer use a new (fresh) connection by force instead of trying to reuse an existing one. This option should be used with caution and only if you understand what it does as it may impact performance negatively.</p>
<p>Related functionality is <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i> which makes sure the connection is closed after use so that it cannot be reused.</p>
<p>Set <i>fresh</i> to 0 to have libcurl attempt reusing an existing connection (default behavior).</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_FRESH_CONNECT, 1L);
    /* this transfer must use a new connection, not reuse an existing */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_NETWORK_CHANGED</b>(3), <b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b>CURLOPT_MAXAGE_CONN</b>(3), <b>CURLOPT_MAXLIFETIME_CONN</b>(3)</p>

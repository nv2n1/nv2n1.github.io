---
title: "CURLINFO_CONN_ID(3)"
name: "curlinfo_conn_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_conn_id/"
description: "CURLINFO_CONN_ID – ID of the last connection"
---

<p>CURLINFO_CONN_ID – ID of the last connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_CONN_ID,
                           curl_off_t *conn_id);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>curl_off_t</i> to receive the connection identifier last used by the handle. Stores -1 if there was no connection used.</p>
<p>The connection id is unique among all connections using the same connection cache. This is implicitly the case for all connections in the same multi handle.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      curl_off_t conn_id;
      result = curl_easy_getinfo(curl, CURLINFO_CONN_ID, &amp;conn_id);
      if(result == CURLE_OK) {
        printf(&quot;Connection used: %&quot; CURL_FORMAT_CURL_OFF_T &quot;\n&quot;, conn_id);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.2.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_XFER_ID</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

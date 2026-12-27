---
title: "CURLINFO_XFER_ID(3)"
name: "curlinfo_xfer_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_xfer_id/"
description: "CURLINFO_XFER_ID – ID of the transfer"
---

<p>CURLINFO_XFER_ID – ID of the transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_XFER_ID,
                           curl_off_t *xfer_id);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>curl_off_t</i> to receive the identifier of the current/last transfer done with the handle. Stores -1 if no transfer has been started yet for the handle.</p>
<p>The transfer id is unique among all transfers performed using the same connection cache. This is implicitly the case for all transfers in the same multi handle.</p> <h2>PROTOCOLS</h2>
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
      curl_off_t xfer_id;
      result = curl_easy_getinfo(curl, CURLINFO_XFER_ID, &amp;xfer_id);
      if(result == CURLE_OK) {
        printf(&quot;Transfer ID: %&quot; CURL_FORMAT_CURL_OFF_T &quot;\n&quot;, xfer_id);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.2.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONN_ID</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

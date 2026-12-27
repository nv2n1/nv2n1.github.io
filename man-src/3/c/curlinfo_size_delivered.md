---
title: "CURLINFO_SIZE_DELIVERED(3)"
name: "curlinfo_size_delivered"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_size_delivered/"
description: "CURLINFO_SIZE_DELIVERED – number of delivered bytes"
---

<p>CURLINFO_SIZE_DELIVERED – number of delivered bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SIZE_DELIVERED,
                           curl_off_t *dlp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>curl_off_t</i> to receive the total amount of bytes that were passed on to the write callback in the download. The amount is only for the latest transfer and gets reset again for each new transfer. This counts actual payload data, what's also commonly called body. All meta and header data is excluded from this amount (unless <i><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a>(3)</i> is set).</p>
<p>The delivered size may differ from the size retrieved with <i>CURLINFO_SIZE_DOWNLOAD_T(3)</i> when <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i> is used for automatic data decompression, as this is then the size of the uncompressed body while <i>CURLINFO_SIZE_DOWNLOAD_T(3)</i> returns the size of the download.</p> <h2>PROTOCOLS</h2>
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
      /* check the size */
      curl_off_t dl;
      result = curl_easy_getinfo(curl, CURLINFO_SIZE_DELIVERED, &amp;dl);
      if(result == CURLE_OK) {
        printf(&quot;Stored %&quot; CURL_FORMAT_CURL_OFF_T &quot; bytes\n&quot;, dl);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONTENT_LENGTH_DOWNLOAD_T</b>(3), <b>CURLINFO_SIZE_DOWNLOAD_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

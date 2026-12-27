---
title: "CURLINFO_SIZE_DOWNLOAD(3)"
name: "curlinfo_size_download"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_size_download/"
description: "CURLINFO_SIZE_DOWNLOAD – number of downloaded bytes"
---

<p>CURLINFO_SIZE_DOWNLOAD – number of downloaded bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SIZE_DOWNLOAD, double *dlp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a double to receive the total amount of bytes that were downloaded. The amount is only for the latest transfer and gets reset again for each new transfer. This counts actual payload data, what's also commonly called body. All meta and header data is excluded and not included in this number.</p>
<p><i>CURLINFO_SIZE_DOWNLOAD_T(3)</i> is a newer replacement that returns a more sensible variable type.</p> <h2>PROTOCOLS</h2>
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
      double dl;
      result = curl_easy_getinfo(curl, CURLINFO_SIZE_DOWNLOAD, &amp;dl);
      if(result == CURLE_OK) {
        printf(&quot;Downloaded %.0f bytes\n&quot;, dl);
      }
    }
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.55.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SIZE_DOWNLOAD_T</b>(3), <b>CURLINFO_SIZE_UPLOAD_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

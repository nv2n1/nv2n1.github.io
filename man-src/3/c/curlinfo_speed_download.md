---
title: "CURLINFO_SPEED_DOWNLOAD(3)"
name: "curlinfo_speed_download"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_speed_download/"
description: "CURLINFO_SPEED_DOWNLOAD – download speed"
---

<p>CURLINFO_SPEED_DOWNLOAD – download speed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SPEED_DOWNLOAD,
                           double *speed);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a double to receive the average download speed that curl measured for the complete download. Measured in bytes/second.</p>
<p><i>CURLINFO_SPEED_DOWNLOAD_T(3)</i> is a newer replacement that returns a more sensible variable type.</p> <h2>PROTOCOLS</h2>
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
      double speed;
      result = curl_easy_getinfo(curl, CURLINFO_SPEED_DOWNLOAD, &amp;speed);
      if(result == CURLE_OK) {
        printf(&quot;Download speed %.0f bytes/sec\n&quot;, speed);
      }
    }
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.55.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SIZE_UPLOAD_T</b>(3), <b>CURLINFO_SPEED_UPLOAD</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

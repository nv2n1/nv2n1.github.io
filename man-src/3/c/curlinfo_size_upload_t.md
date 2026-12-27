---
title: "CURLINFO_SIZE_UPLOAD_T(3)"
name: "curlinfo_size_upload_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_size_upload_t/"
description: "CURLINFO_SIZE_UPLOAD_T – number of uploaded bytes"
---

<p>CURLINFO_SIZE_UPLOAD_T – number of uploaded bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SIZE_UPLOAD_T,
                           curl_off_t *uploadp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>curl_off_t</i> to receive the total amount of bytes that were uploaded.</p> <h2>PROTOCOLS</h2>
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
      curl_off_t ul;
      result = curl_easy_getinfo(curl, CURLINFO_SIZE_UPLOAD_T, &amp;ul);
      if(result == CURLE_OK) {
        printf(&quot;Uploaded %&quot; CURL_FORMAT_CURL_OFF_T &quot; bytes\n&quot;, ul);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.55.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SIZE_DOWNLOAD_T</b>(3), <b>CURLINFO_SIZE_UPLOAD</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

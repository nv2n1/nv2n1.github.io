---
title: "CURLINFO_CONTENT_LENGTH_DOWNLOAD(3)"
name: "curlinfo_content_length_download"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_content_length_download/"
description: "CURLINFO_CONTENT_LENGTH_DOWNLOAD – content-length of download"
---

<p>CURLINFO_CONTENT_LENGTH_DOWNLOAD – content-length of download</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_CONTENT_LENGTH_DOWNLOAD,
                           double *content_length);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a double to receive the content-length of the download. This is the value read from the Content-Length: field. This returns -1 if the size is not known.</p>
<p><i>CURLINFO_CONTENT_LENGTH_DOWNLOAD_T(3)</i> is a newer replacement that returns a more sensible variable type.</p> <h2>PROTOCOLS</h2>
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
      double cl;
      result = curl_easy_getinfo(curl, CURLINFO_CONTENT_LENGTH_DOWNLOAD, &amp;cl);
      if(result == CURLE_OK) {
        printf(&quot;Size: %.0f\n&quot;, cl);
      }
    }
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.55.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.6.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONTENT_LENGTH_UPLOAD</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

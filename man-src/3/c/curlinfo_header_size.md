---
title: "CURLINFO_HEADER_SIZE(3)"
name: "curlinfo_header_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_header_size/"
description: "CURLINFO_HEADER_SIZE – size of response headers"
---

<p>CURLINFO_HEADER_SIZE – size of response headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_HEADER_SIZE, long *sizep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the total size of all the headers received. Measured in number of bytes.</p>
<p>The total includes the size of any received headers suppressed by <i>CURLOPT_SUPPRESS_CONNECT_HEADERS(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long size;
      result = curl_easy_getinfo(curl, CURLINFO_HEADER_SIZE, &amp;size);
      if(result == CURLE_OK)
        printf(&quot;Header size: %ld bytes\n&quot;, size);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REQUEST_SIZE</b>(3), <b>CURLINFO_SIZE_DOWNLOAD</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

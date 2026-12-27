---
title: "CURLINFO_SCHEME(3)"
name: "curlinfo_scheme"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_scheme/"
description: "CURLINFO_SCHEME – URL scheme used in transfer"
---

<p>CURLINFO_SCHEME – URL scheme used in transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SCHEME, char **scheme);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive the pointer to a null-terminated string holding the URL scheme used for the most recent transfer done with this CURL <b>handle</b>. The scheme might also sometimes be referred to as the protocol.</p>
<p>The <b>scheme</b> pointer is NULL or points to private memory. You <b>must not</b> free it. The memory gets freed automatically when you call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> on the corresponding curl handle.</p>
<p>The returned scheme might be upper or lowercase. Do comparisons case insensitively.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      char *scheme = NULL;
      curl_easy_getinfo(curl, CURLINFO_SCHEME, &amp;scheme);
      if(scheme)
        printf(&quot;scheme: %s\n&quot;, scheme); /* scheme: HTTP */
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_EFFECTIVE_URL</b>(3), <b>CURLINFO_PROTOCOL</b>(3), <b>CURLINFO_RESPONSE_CODE</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

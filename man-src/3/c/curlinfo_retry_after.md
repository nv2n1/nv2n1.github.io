---
title: "CURLINFO_RETRY_AFTER(3)"
name: "curlinfo_retry_after"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_retry_after/"
description: "CURLINFO_RETRY_AFTER – returns the Retry-After retry delay"
---

<p>CURLINFO_RETRY_AFTER – returns the Retry-After retry delay</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_RETRY_AFTER,
                           curl_off_t *retry);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_off_t variable to receive the number of seconds the HTTP server suggests the client should wait until the next request is issued. The information from the &quot;Retry-After:&quot; header.</p>
<p>While the HTTP header might contain a fixed date string, the <i>CURLINFO_RETRY_AFTER(3)</i> always returns the number of seconds to wait - or zero if there was no header or the header could not be parsed.</p>
<p>This option used to return a negative wait time if the server provided a date in the past. Since 8.12.0, a negative wait time is returned as zero. In any case we recommend checking that the wait time is within an acceptable range for your circumstance.</p> <h2>DEFAULT</h2>
<p>Zero if there was no header.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      curl_off_t wait = 0;
      curl_easy_getinfo(curl, CURLINFO_RETRY_AFTER, &amp;wait);
      if(wait)
        printf(&quot;Wait for %&quot; CURL_FORMAT_CURL_OFF_T &quot; seconds\n&quot;, wait);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.66.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3), <b>curl_easy_header</b>(3)</p>

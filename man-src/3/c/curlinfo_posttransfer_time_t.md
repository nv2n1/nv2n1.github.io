---
title: "CURLINFO_POSTTRANSFER_TIME_T(3)"
name: "curlinfo_posttransfer_time_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_posttransfer_time_t/"
description: "CURLINFO_POSTTRANSFER_TIME_T – time to last byte sent"
---

<p>CURLINFO_POSTTRANSFER_TIME_T – time to last byte sent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_POSTTRANSFER_TIME_T,
                           curl_off_t *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_off_t to receive the time, in microseconds, it took from the start until the last byte is sent by libcurl.</p>
<p>When a redirect is followed, the time from each request is added together.</p>
<p>See also the TIMES overview in the <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> man page.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      curl_off_t posttransfer;
      result = curl_easy_getinfo(curl, CURLINFO_POSTTRANSFER_TIME_T,
                              &amp;posttransfer);
      if(result == CURLE_OK) {
        printf(&quot;Request sent after: %&quot; CURL_FORMAT_CURL_OFF_T &quot;.%06ld s&quot;,
               posttransfer / 1000000, (long)(posttransfer % 1000000));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.10.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRETRANSFER_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

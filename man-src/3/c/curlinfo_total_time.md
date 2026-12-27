---
title: "CURLINFO_TOTAL_TIME(3)"
name: "curlinfo_total_time"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_total_time/"
description: "CURLINFO_TOTAL_TIME – total time of previous transfer"
---

<p>CURLINFO_TOTAL_TIME – total time of previous transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_TOTAL_TIME, double *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a double to receive the total time in seconds for the previous transfer, including name resolving, TCP connect etc. The double represents the time in seconds, including fractions.</p>
<p>When a redirect is followed, the time from each request is added together.</p>
<p>See also the TIMES overview in the <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> man page.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    double total;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      result = curl_easy_getinfo(curl, CURLINFO_TOTAL_TIME, &amp;total);
      if(result == CURLE_OK) {
        printf(&quot;Time: %.1f&quot;, total);
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_TOTAL_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

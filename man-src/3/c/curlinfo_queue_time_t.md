---
title: "CURLINFO_QUEUE_TIME_T(3)"
name: "curlinfo_queue_time_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_queue_time_t/"
description: "CURLINFO_QUEUE_TIME_T – time this transfer was queued"
---

<p>CURLINFO_QUEUE_TIME_T – time this transfer was queued</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_QUEUE_TIME_T,
                           curl_off_t *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_off_t to receive the time, in microseconds, this transfer was held in a waiting queue before it started &quot;for real&quot;. A transfer might be put in a queue if after getting started, it cannot create a new connection etc due to set conditions and limits imposed by the application.</p>
<p>See also the TIMES overview in the <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> man page.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_off_t queue;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      result = curl_easy_getinfo(curl, CURLINFO_QUEUE_TIME_T, &amp;queue);
      if(result == CURLE_OK) {
        printf(&quot;Queued: %&quot; CURL_FORMAT_CURL_OFF_T &quot;.%06ld us&quot;, queue / 1000000,
               (long)(queue % 1000000));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.6.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_STARTTRANSFER_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

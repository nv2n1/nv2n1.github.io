---
title: "curlopt_low_speed_limit(3)"
name: "curlopt_low_speed_limit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_low_speed_limit/"
description: "curlopt_low_speed_limit – low speed limit in bytes per second"
---

<p>CURLOPT_LOW_SPEED_LIMIT – low speed limit in bytes per second</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_LOW_SPEED_LIMIT,
                          long speedlimit);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter. It contains the average transfer speed in bytes per second that the transfer should be below during <i><a href="/docs/linux/man/3-curlopt_low_speed_time/">CURLOPT_LOW_SPEED_TIME</a>(3)</i> seconds for libcurl to consider it to be too slow and abort.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* abort if slower than 30 bytes/sec during 60 seconds */
    curl_easy_setopt(curl, CURLOPT_LOW_SPEED_TIME, 60L);
    curl_easy_setopt(curl, CURLOPT_LOW_SPEED_LIMIT, 30L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OPERATION_TIMEDOUT) {
      printf(&quot;Timeout.\n&quot;);
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_low_speed_time/">CURLOPT_LOW_SPEED_TIME</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_send_speed_large/">CURLOPT_MAX_SEND_SPEED_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3)</p>

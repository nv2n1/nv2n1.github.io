---
title: "curlopt_tcp_keepidle(3)"
name: "curlopt_tcp_keepidle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tcp_keepidle/"
description: "curlopt_tcp_keepidle – TCP keep-alive idle time wait"
---

<p>CURLOPT_TCP_KEEPIDLE – TCP keep-alive idle time wait</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TCP_KEEPIDLE, long delay);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. Sets the <i>delay</i>, in seconds, to wait while the connection is idle before sending keepalive probes. Not all operating systems support this option.</p>
<p>The maximum value this accepts is 2147483648. Any larger value is capped to this amount.</p> <h2>DEFAULT</h2>
<p>60</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tcp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* enable TCP keep-alive for this transfer */
    curl_easy_setopt(curl, CURLOPT_TCP_KEEPALIVE, 1L);
    /* set keep-alive idle time to 120 seconds */
    curl_easy_setopt(curl, CURLOPT_TCP_KEEPIDLE, 120L);
    /* interval time between keep-alive probes: 60 seconds */
    curl_easy_setopt(curl, CURLOPT_TCP_KEEPINTVL, 60L);
    /* maximum number of keep-alive probes: 3 */
    curl_easy_setopt(curl, CURLOPT_TCP_KEEPCNT, 3L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.25.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a></b>(3), <b>CURLOPT_TCP_KEEPCNT</b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepintvl/">CURLOPT_TCP_KEEPINTVL</a></b>(3)</p>

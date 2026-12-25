---
title: "curlopt_tcp_keepalive(3)"
name: "curlopt_tcp_keepalive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tcp_keepalive/"
description: "curlopt_tcp_keepalive – TCP keep-alive probing"
---

<p>CURLOPT_TCP_KEEPALIVE – TCP keep-alive probing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TCP_KEEPALIVE, long probe);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If set to 1, TCP keepalive probes are used. The delay and frequency of these probes can be controlled by the <i><a href="/docs/linux/man/3-curlopt_tcp_keepidle/">CURLOPT_TCP_KEEPIDLE</a>(3)</i>, <i><a href="/docs/linux/man/3-curlopt_tcp_keepintvl/">CURLOPT_TCP_KEEPINTVL</a>(3)</i>, and <i>CURLOPT_TCP_KEEPCNT(3)</i> options, provided the operating system supports them. Set to 0 (default behavior) to disable keepalive probes.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tcp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* enable TCP keep-alive for this transfer */
    curl_easy_setopt(curl, CURLOPT_TCP_KEEPALIVE, 1L);
    /* keep-alive idle time to 120 seconds */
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
<p><b><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3), <b>CURLOPT_TCP_KEEPCNT</b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepidle/">CURLOPT_TCP_KEEPIDLE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepintvl/">CURLOPT_TCP_KEEPINTVL</a></b>(3)</p>

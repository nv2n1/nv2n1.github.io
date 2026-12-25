---
title: "curlopt_connecttimeout_ms(3)"
name: "curlopt_connecttimeout_ms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_connecttimeout_ms/"
description: "curlopt_connecttimeout_ms – timeout for the connect phase"
---

<p>CURLOPT_CONNECTTIMEOUT_MS – timeout for the connect phase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CONNECTTIMEOUT_MS,
                          long timeout);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. It sets the maximum time in milliseconds that you allow the connection phase to take. This timeout only limits the connection phase, it has no impact once libcurl has connected. The connection phase includes the name resolve (DNS) and all protocol handshakes and negotiations until there is an established connection with the remote side.</p>
<p>Set this option to zero to switch to the default built-in connection timeout - 300 seconds. See also the <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i> option.</p>
<p><i><a href="/docs/linux/man/3-curlopt_connecttimeout/">CURLOPT_CONNECTTIMEOUT</a>(3)</i> is the same function but set in seconds.</p>
<p>If both <i><a href="/docs/linux/man/3-curlopt_connecttimeout/">CURLOPT_CONNECTTIMEOUT</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i> are set, the value set last is used.</p>
<p>The connection timeout is included in the general all-covering <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i>:</p>
<p>With <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i> set to 3000 and <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i> set to 5000, the operation can never last longer than 5000 milliseconds, and the connection phase cannot last longer than 3000 milliseconds.</p>
<p>With <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i> set to 4000 and <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i> set to 2000, the operation can never last longer than 2000 milliseconds. Including the connection phase.</p>
<p>This option may cause libcurl to use the SIGALRM signal to timeout system calls on builds not using asynch DNS. In Unix-like systems, this might cause signals to be used unless <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> is set.</p> <h2>DEFAULT</h2>
<p>300000</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* complete connection within 10000 milliseconds */
    curl_easy_setopt(curl, CURLOPT_CONNECTTIMEOUT_MS, 10000L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a></b>(3)</p>

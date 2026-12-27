---
title: "CURLOPT_SERVER_RESPONSE_TIMEOUT(3)"
name: "curlopt_server_response_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_server_response_timeout/"
description: "CURLOPT_SERVER_RESPONSE_TIMEOUT – time allowed to wait for server response"
---

<p>CURLOPT_SERVER_RESPONSE_TIMEOUT – time allowed to wait for server response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SERVER_RESPONSE_TIMEOUT,
                          long timeout);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. It tells libcurl to wait no longer than <i>timeout</i> seconds for responses on sent commands. If no response is received within this period, the connection is considered dead and the transfer fails.</p>
<p>It is recommended that if used in conjunction with <i><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a>(3)</i>, you set <i>CURLOPT_SERVER_RESPONSE_TIMEOUT(3)</i> to a value smaller than <i><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>60 seconds</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, imap, pop3, scp, sftp and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/slow.txt&quot;);
    /* wait no more than 23 seconds */
    curl_easy_setopt(curl, CURLOPT_SERVER_RESPONSE_TIMEOUT, 23L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was formerly known as CURLOPT_FTP_RESPONSE_TIMEOUT.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_connecttimeout/">CURLOPT_CONNECTTIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a></b>(3), <b>CURLOPT_SERVER_RESPONSE_TIMEOUT_MS</b>(3), <b><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a></b>(3)</p>

---
title: "curlopt_max_send_speed_large(3)"
name: "curlopt_max_send_speed_large"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_max_send_speed_large/"
description: "curlopt_max_send_speed_large – rate limit data upload speed"
---

<p>CURLOPT_MAX_SEND_SPEED_LARGE – rate limit data upload speed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAX_SEND_SPEED_LARGE,
                          curl_off_t maxspeed);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a curl_off_t as parameter with the <i>maxspeed</i>. If an upload exceeds this speed (counted in bytes per second) the transfer pauses to keep the average speed less than or equal to the parameter value. Defaults to unlimited speed.</p>
<p>This is not an exact science. libcurl attempts to keep the average speed below the given threshold over a period time.</p>
<p>If you set <i>maxspeed</i> to a value lower than <i>CURLOPT_UPLOAD_BUFFERSIZE(3)</i>, libcurl might &quot;shoot over&quot; the limit on its first send and still send off a full buffer.</p>
<p>This option does not affect transfer speeds done with FILE:// URLs.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* cap the upload speed to 1000 bytes/sec */
    curl_easy_setopt(curl, CURLOPT_MAX_SEND_SPEED_LARGE, (curl_off_t)1000);
    /* (set some upload options as well) */
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3)</p>

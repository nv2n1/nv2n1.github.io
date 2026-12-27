---
title: "CURLINFO_APPCONNECT_TIME(3)"
name: "curlinfo_appconnect_time"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_appconnect_time/"
description: "CURLINFO_APPCONNECT_TIME – time until the SSL/SSH handshake is completed"
---

<p>CURLINFO_APPCONNECT_TIME – time until the SSL/SSH handshake is completed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_APPCONNECT_TIME,
                           double *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a double to receive the time, in seconds, it took from the start until the SSL/SSH connect/handshake to the remote host was completed. This time is most often close to the <i>CURLINFO_PRETRANSFER_TIME(3)</i> time, except for cases such as HTTP multiplexing where the pretransfer time can be delayed due to waits in line for the stream and more.</p>
<p>When a redirect is followed, the time from each request is added together.</p>
<p>See also the TIMES overview in the <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> man page.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    double connect;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      result = curl_easy_getinfo(curl, CURLINFO_APPCONNECT_TIME, &amp;connect);
      if(result == CURLE_OK) {
        printf(&quot;Time: %.1f&quot;, connect);
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_APPCONNECT_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

---
title: "CURLINFO_PRETRANSFER_TIME_T(3)"
name: "curlinfo_pretransfer_time_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_pretransfer_time_t/"
description: "CURLINFO_PRETRANSFER_TIME_T – time to transfer start"
---

<p>CURLINFO_PRETRANSFER_TIME_T – time to transfer start</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PRETRANSFER_TIME_T,
                           curl_off_t *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_off_t to receive the time, in microseconds, it took from the start until the file transfer is about to begin.</p>
<p>This time-stamp includes all pre-transfer commands and negotiations that are specific to the particular protocol(s) involved. It includes the sending of the protocol-specific instructions that trigger a transfer.</p>
<p>When a redirect is followed, the time from each request is added together.</p>
<p>See also the TIMES overview in the <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> man page.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_off_t pretransfer;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      result = curl_easy_getinfo(curl, CURLINFO_PRETRANSFER_TIME_T,
                                 &amp;pretransfer);
      if(result == CURLE_OK) {
        printf(&quot;Time: %&quot; CURL_FORMAT_CURL_OFF_T &quot;.%06ld\n&quot;,
               pretransfer / 1000000,
               (long)(pretransfer % 1000000));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.61.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONNECT_TIME</b>(3), <b>CURLINFO_PRETRANSFER_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

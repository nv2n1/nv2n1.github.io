---
title: "curlopt_rtsp_client_cseq(3)"
name: "curlopt_rtsp_client_cseq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_rtsp_client_cseq/"
description: "curlopt_rtsp_client_cseq – RTSP client CSEQ number"
---

<p>CURLOPT_RTSP_CLIENT_CSEQ – RTSP client CSEQ number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RTSP_CLIENT_CSEQ, long cseq);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long to set the CSEQ number to issue for the next RTSP request. Useful if the application is resuming a previously broken connection. The CSEQ increments from this new number henceforth.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;rtsp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_RTSP_CLIENT_CSEQ, 1234L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RTSP_CLIENT_CSEQ</b>(3), <b>CURLINFO_RTSP_SERVER_CSEQ</b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_server_cseq/">CURLOPT_RTSP_SERVER_CSEQ</a></b>(3)</p>

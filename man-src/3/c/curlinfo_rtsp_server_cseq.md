---
title: "CURLINFO_RTSP_SERVER_CSEQ(3)"
name: "curlinfo_rtsp_server_cseq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_rtsp_server_cseq/"
description: "CURLINFO_RTSP_SERVER_CSEQ – next RTSP server CSeq"
---

<p>CURLINFO_RTSP_SERVER_CSEQ – next RTSP server CSeq</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_RTSP_SERVER_CSEQ,
                           long *cseq);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the next CSeq that is expected to be used by the application.</p>
<p>Listening for server initiated requests is not implemented.</p>
<p>Applications wishing to resume an RTSP session on another connection should retrieve this info before closing the active connection.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;rtsp://rtsp.example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long cseq;
      curl_easy_getinfo(curl, CURLINFO_RTSP_SERVER_CSEQ, &amp;cseq);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RTSP_CSEQ_RECV</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

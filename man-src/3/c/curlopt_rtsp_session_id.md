---
title: "curlopt_rtsp_session_id(3)"
name: "curlopt_rtsp_session_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_rtsp_session_id/"
description: "curlopt_rtsp_session_id – RTSP session ID"
---

<p>CURLOPT_RTSP_SESSION_ID – RTSP session ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RTSP_SESSION_ID, char *id);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as a parameter to set the value of the current RTSP Session ID for the handle. Useful for resuming an in-progress session. Once this value is set to any non-NULL value, libcurl returns <i>CURLE_RTSP_SESSION_ERROR</i> if the ID received from the server does not match. If unset (or set to NULL), libcurl automatically sets the ID the first time the server sets it in a response.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p><b>WARNING:</b> when changing the URL's origin in a reused easy handle, you might want to set or clear the Session ID to avoid reuse across different hosts.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    char *prev_id = &quot;old&quot;; /* previously retrieved RTSP session ID */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;rtsp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_RTSP_SESSION_ID, prev_id);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_stream_uri/">CURLOPT_RTSP_STREAM_URI</a></b>(3)</p>

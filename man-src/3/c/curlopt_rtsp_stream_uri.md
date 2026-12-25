---
title: "curlopt_rtsp_stream_uri(3)"
name: "curlopt_rtsp_stream_uri"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_rtsp_stream_uri/"
description: "curlopt_rtsp_stream_uri – RTSP stream URI"
---

<p>CURLOPT_RTSP_STREAM_URI – RTSP stream URI</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RTSP_STREAM_URI, char *URI);</code></pre><h2>DESCRIPTION</h2>
<p>Set the stream <i>URI</i> to operate on by passing a char * . For example, a single session may be controlling <i>rtsp://foo/twister/audio</i> and <i>rtsp://foo/twister/video</i> and the application can switch to the appropriate stream using this option. If unset, libcurl defaults to operating on generic server options by passing '*' in the place of the RTSP Stream URI. This option is distinct from <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i>. When working with RTSP, the <i><a href="/docs/linux/man/3-curlopt_rtsp_stream_uri/">CURLOPT_RTSP_STREAM_URI</a>(3)</i> indicates what URL to send to the server in the request header while the <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> indicates where to make the connection to. (e.g. the <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> for the above examples might be set to <i>rtsp://foo/twister</i></p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>&quot;*&quot;</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;rtsp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_RTSP_STREAM_URI,
                     &quot;rtsp://foo.example.com/twister/video&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_transport/">CURLOPT_RTSP_TRANSPORT</a></b>(3)</p>

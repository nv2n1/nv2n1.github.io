---
title: "curlopt_range(3)"
name: "curlopt_range"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_range/"
description: "curlopt_range – byte range to request"
---

<p>CURLOPT_RANGE – byte range to request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RANGE, char *range);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should contain the specified range you want to retrieve. It should be in the format &quot;X-Y&quot;, where either X or Y may be left out and X and Y are byte indexes.</p>
<p>HTTP transfers also support several intervals, separated with commas as in <i>&quot;X-Y,N-M&quot;</i>. Using this kind of multiple intervals causes the HTTP server to send the response document in pieces (using standard MIME separation techniques) as a multiple part response which libcurl returns as-is. It contains meta information in addition to the requested bytes. Parsing or otherwise transforming this response is the responsibility of the caller.</p>
<p>Unfortunately, the HTTP standard (RFC 7233 section 3.1) allows servers to ignore range requests so even when you set <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i> for a request, you may end up getting the full response sent back.</p>
<p>For RTSP, the formatting of a range should follow RFC 2326 Section 12.29. For RTSP, byte ranges are <b>not</b> permitted. Instead, ranges should be given in <b>npt</b>, <b>utc</b>, or <b>smpte</b> formats.</p>
<p>For HTTP PUT uploads this option should not be used, since it may conflict with other options.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects file, ftp, http, rtsp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* get the first 200 bytes */
    curl_easy_setopt(curl, CURLOPT_RANGE, &quot;0-199&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>FILE since 7.18.0, RTSP since 7.20.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resume_from/">CURLOPT_RESUME_FROM</a></b>(3)</p>

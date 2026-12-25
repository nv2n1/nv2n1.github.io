---
title: "curlopt_buffersize(3)"
name: "curlopt_buffersize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_buffersize/"
description: "curlopt_buffersize – receive buffer size"
---

<p>CURLOPT_BUFFERSIZE – receive buffer size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_BUFFERSIZE, long size);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long specifying your preferred <i>size</i> (in bytes) for the receive buffer in libcurl. The main point of this would be that the write callback gets called more often and with smaller chunks. Secondly, for some protocols, there is a benefit of having a larger buffer for performance.</p>
<p>This is treated as a request, not an order. You cannot be guaranteed to actually get the given size.</p>
<p>This buffer size is by default <i>CURL_MAX_WRITE_SIZE</i> (16kB). The maximum buffer size allowed to be set is <i>CURL_MAX_READ_SIZE</i> (10MB). The minimum buffer size allowed to be set is 1024.</p>
<p>DO NOT set this option on a handle that is currently used for an active transfer as that may lead to unintended consequences.</p>
<p>The maximum size was 512kB until 7.88.0.</p>
<p>Starting in libcurl 8.7.0, there is a single transfer buffer allocated per multi handle. This buffer is used by all easy handles added to a multi handle no matter how many parallel transfers there are. The buffer remains allocated as long as there are active transfers.</p> <h2>DEFAULT</h2>
<p>CURL_MAX_WRITE_SIZE (16kB)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/foo.bin&quot;);
    /* ask libcurl to allocate a larger receive buffer */
    curl_easy_setopt(curl, CURLOPT_BUFFERSIZE, 120000L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3), <b>CURLOPT_UPLOAD_BUFFERSIZE</b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>

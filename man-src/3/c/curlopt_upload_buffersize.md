---
title: "CURLOPT_UPLOAD_BUFFERSIZE(3)"
name: "curlopt_upload_buffersize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_upload_buffersize/"
description: "CURLOPT_UPLOAD_BUFFERSIZE – upload buffer size"
---

<p>CURLOPT_UPLOAD_BUFFERSIZE – upload buffer size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_UPLOAD_BUFFERSIZE, long size);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long specifying your preferred <i>size</i> (in bytes) for the upload buffer in libcurl. It makes libcurl uses a larger buffer that gets passed to the next layer in the stack to get sent off. In some setups and for some protocols, there is a huge performance benefit of having a larger upload buffer.</p>
<p>This is treated as a request, not an order. You cannot be guaranteed to actually get the given size.</p>
<p>The upload buffer size is by default 64 kilobytes. The maximum buffer size allowed to be set is 2 megabytes. The minimum buffer size allowed to be set is 16 kilobytes.</p>
<p>The upload buffer is allocated on-demand - so if the handle is not used for upload, this buffer is not allocated at all.</p>
<p>DO NOT set this option on a handle that is currently used for an active transfer as that may lead to unintended consequences.</p> <h2>DEFAULT</h2>
<p>65536 bytes</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/foo.bin&quot;);
    /* ask libcurl to allocate a larger upload buffer */
    curl_easy_setopt(curl, CURLOPT_UPLOAD_BUFFERSIZE, 120000L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_buffersize/">CURLOPT_BUFFERSIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a></b>(3)</p>

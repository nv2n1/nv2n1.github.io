---
title: "curlopt_maxfilesize(3)"
name: "curlopt_maxfilesize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_maxfilesize/"
description: "curlopt_maxfilesize – maximum file size allowed to download"
---

<p>CURLOPT_MAXFILESIZE – maximum file size allowed to download</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAXFILESIZE, long size);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter. This specifies the maximum accepted <i>size</i> (in bytes) of a file to download. If the file requested is found larger than this value, the transfer is aborted and <i>CURLE_FILESIZE_EXCEEDED</i> is returned. Passing a zero <i>size</i> disables this, and passing a negative <i>size</i> yields a <i>CURLE_BAD_FUNCTION_ARGUMENT</i>.</p>
<p>The file size is not always known prior to the download start, and for such transfers this option has no effect - even if the file transfer eventually ends up being larger than this given limit.</p>
<p>If you want a limit above 2GB, use <i><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a>(3)</i>.</p>
<p>Since 8.4.0, this option also stops ongoing transfers if they reach this threshold.</p>
<p>Since 8.20.0, this option also stops ongoing transfers that would reach this threshold due to automatic decompression using <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>0, meaning disabled.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* refuse to download if larger than 1000 bytes */
    curl_easy_setopt(curl, CURLOPT_MAXFILESIZE, 1000L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.8</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a></b>(3)</p>

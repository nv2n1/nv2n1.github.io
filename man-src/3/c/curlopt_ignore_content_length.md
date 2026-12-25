---
title: "curlopt_ignore_content_length(3)"
name: "curlopt_ignore_content_length"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ignore_content_length/"
description: "curlopt_ignore_content_length – ignore content length"
---

<p>CURLOPT_IGNORE_CONTENT_LENGTH – ignore content length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_IGNORE_CONTENT_LENGTH,
                          long ignore);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>ignore</i> is set to 1L, ignore the Content-Length header in the HTTP response and ignore asking for or relying on it for FTP transfers.</p>
<p>This is useful for doing HTTP transfers with ancient web servers which report incorrect content length for files over 2 gigabytes. If this option is used, curl cannot accurately report progress, and it instead stops the download when the server ends the connection.</p>
<p>It is also useful with FTP when for example the file is growing while the transfer is in progress which otherwise unconditionally causes libcurl to report error.</p>
<p>Only use this option if strictly necessary.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp and http</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* we know the server is silly, ignore content-length */
    curl_easy_setopt(curl, CURLOPT_IGNORE_CONTENT_LENGTH, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Support for FTP added in 7.46.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.14.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a></b>(3)</p>

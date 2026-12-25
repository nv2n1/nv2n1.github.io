---
title: "curlopt_http_content_decoding(3)"
name: "curlopt_http_content_decoding"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_http_content_decoding/"
description: "curlopt_http_content_decoding – HTTP content decoding control"
---

<p>CURLOPT_HTTP_CONTENT_DECODING – HTTP content decoding control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTP_CONTENT_DECODING,
                          long enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long to tell libcurl how to act on content decoding. If set to zero, content decoding is disabled. If set to 1 it is enabled. libcurl has no default content decoding but requires you to use <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i> for that.</p> <h2>DEFAULT</h2>
<p>1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTP_CONTENT_DECODING, 0L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>

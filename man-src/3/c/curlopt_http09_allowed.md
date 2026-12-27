---
title: "CURLOPT_HTTP09_ALLOWED(3)"
name: "curlopt_http09_allowed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_http09_allowed/"
description: "CURLOPT_HTTP09_ALLOWED – allow HTTP/0.9 response"
---

<p>CURLOPT_HTTP09_ALLOWED – allow HTTP/0.9 response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTP09_ALLOWED, long allowed);</code></pre><h2>DESCRIPTION</h2>
<p>Pass the long argument <i>allowed</i> set to 1L to allow HTTP/0.9 responses.</p>
<p>An HTTP/0.9 response is a server response entirely without headers and only a body. You can connect to lots of random TCP services and still get a response that curl might consider to be HTTP/0.9.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTP09_ALLOWED, 1L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>curl allowed HTTP/0.9 responses by default before 7.66.0</p>
<p>Since 7.66.0, libcurl requires this option set to 1L to allow HTTP/0.9 responses.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.64.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3)</p>

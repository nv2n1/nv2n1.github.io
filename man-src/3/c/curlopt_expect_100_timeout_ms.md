---
title: "curlopt_expect_100_timeout_ms(3)"
name: "curlopt_expect_100_timeout_ms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_expect_100_timeout_ms/"
description: "curlopt_expect_100_timeout_ms – timeout for Expect: 100-continue response"
---

<p>CURLOPT_EXPECT_100_TIMEOUT_MS – timeout for Expect: 100-continue response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_EXPECT_100_TIMEOUT_MS,
                          long milliseconds);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long to tell libcurl the number of <i>milliseconds</i> to wait for a server response with the HTTP status 100 (Continue), 417 (Expectation Failed) or similar after sending an HTTP request containing an Expect: 100-continue header. If this times out before a response is received, the request body is sent anyway.</p> <h2>DEFAULT</h2>
<p>1000 milliseconds</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* wait 3 seconds for 100-continue */
    curl_easy_setopt(curl, CURLOPT_EXPECT_100_TIMEOUT_MS, 3000L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.36.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a></b>(3)</p>

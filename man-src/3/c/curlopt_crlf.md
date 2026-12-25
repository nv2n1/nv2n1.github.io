---
title: "curlopt_crlf(3)"
name: "curlopt_crlf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_crlf/"
description: "curlopt_crlf – CRLF conversion"
---

<p>CURLOPT_CRLF – CRLF conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CRLF, long conv);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If the value is set to 1 (one), libcurl converts Unix newlines to CRLF newlines on transfers. Disable this option again by setting the value to 0 (zero).</p>
<p>This is a legacy option of questionable use.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_CRLF, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_conv_from_network_function/">CURLOPT_CONV_FROM_NETWORK_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_conv_to_network_function/">CURLOPT_CONV_TO_NETWORK_FUNCTION</a></b>(3)</p>

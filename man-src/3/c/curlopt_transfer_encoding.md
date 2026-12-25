---
title: "curlopt_transfer_encoding(3)"
name: "curlopt_transfer_encoding"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_transfer_encoding/"
description: "curlopt_transfer_encoding – ask for HTTP Transfer Encoding"
---

<p>CURLOPT_TRANSFER_ENCODING – ask for HTTP Transfer Encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TRANSFER_ENCODING,
                          long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 1L to <i>enable</i> or 0 to disable.</p>
<p>Adds a request for compressed Transfer Encoding in the outgoing HTTP request. If the server supports this and so desires, it can respond with the HTTP response sent using a compressed Transfer-Encoding that is automatically uncompressed by libcurl on reception.</p>
<p>Transfer-Encoding differs slightly from the Content-Encoding you ask for with <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i> in that a Transfer-Encoding is strictly meant to be for the transfer and thus must be decoded before the data arrives in the client. Traditionally, Transfer-Encoding has been much less used and supported by both HTTP clients and HTTP servers.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_TRANSFER_ENCODING, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_http_transfer_decoding/">CURLOPT_HTTP_TRANSFER_DECODING</a></b>(3)</p>

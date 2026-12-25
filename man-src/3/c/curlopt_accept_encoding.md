---
title: "curlopt_accept_encoding(3)"
name: "curlopt_accept_encoding"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_accept_encoding/"
description: "curlopt_accept_encoding – automatic decompression of HTTP downloads"
---

<p>CURLOPT_ACCEPT_ENCODING – automatic decompression of HTTP downloads</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ACCEPT_ENCODING, char *enc);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer argument specifying what encoding you would like.</p>
<p>Sets the contents of the <i>Accept-Encoding:</i> header sent in an HTTP request, and enables decoding of a response when a <i>Content-Encoding:</i> header is received.</p>
<p>libcurl potentially supports several different compressed encodings depending on what support that has been built-in.</p>
<p>To aid applications not having to bother about what specific algorithms this particular libcurl build supports, libcurl allows a zero-length string to be set (&quot;&quot;) to ask for an <i>Accept-Encoding:</i> header to be used that contains all built-in supported encodings.</p>
<p>Alternatively, you can specify exactly the encoding or list of encodings you want in the response. The following encodings are supported: <i>identity</i>, meaning non-compressed, <i>deflate</i> which requests the server to compress its response using the zlib algorithm, <i>gzip</i> which requests the gzip algorithm, (since curl 7.57.0) <i>br</i> which is brotli and (since curl 7.72.0) <i>zstd</i> which is zstd. Provide them in the string as a comma-separated list of accepted encodings, like: <b>&quot;br, gzip, deflate&quot;</b>.</p>
<p>Set <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i> to NULL to explicitly disable it, which makes libcurl not send an <i>Accept-Encoding:</i> header and not decompress received contents automatically.</p>
<p>You can also opt to include the <i>Accept-Encoding:</i> header in your request with <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> but then there is no automatic decompressing when receiving data.</p>
<p>Setting this option is a request, not an order; the server may or may not do it. It must be set (to any non-NULL value) or else any encoding done by the server is ignored.</p>
<p>Servers might respond with <i>Content-Encoding:</i> even without getting a <i>Accept-Encoding:</i> in the request. Servers might respond with a different content encoding than what was asked for in the request.</p>
<p>The <i>Content-Length:</i> header field servers send for a compressed response is supposed to indicate the length of the compressed content so when auto decoding is enabled it may not match the sum of bytes reported by the write callbacks (although, sending the length of the non-compressed content is a common server mistake).</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones.</p>
<p><b>WARNING:</b> when decompressing data, even tiny transfers might be expanded and generate a huge amount of bytes. You might want to limit using this option to only known and trusted sites using secure protocols, perhaps in combination with <i><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a>(3)</i>.</p> <h2>HISTORY</h2>
<p>This option was called CURLOPT_ENCODING before 7.21.6</p> <h2>NOTES</h2>
<p>The specific libcurl you are using must have been built with zlib to be able to decompress gzip and deflate responses, with the brotli library to decompress brotli responses and with the zstd library to decompress zstd responses.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* enable all supported built-in compressions */
    curl_easy_setopt(curl, CURLOPT_ACCEPT_ENCODING, &quot;&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_http_content_decoding/">CURLOPT_HTTP_CONTENT_DECODING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_transfer_encoding/">CURLOPT_TRANSFER_ENCODING</a></b>(3)</p>

---
title: "curlopt_header(3)"
name: "curlopt_header"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_header/"
description: "curlopt_header – pass headers to the data stream"
---

<p>CURLOPT_HEADER – pass headers to the data stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HEADER, long onoff);</code></pre><h2>DESCRIPTION</h2>
<p>Pass the long value <i>onoff</i> set to 1 to ask libcurl to include the headers in the write callback (<i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>). This option is relevant for protocols that actually have headers or other meta-data (like HTTP and FTP).</p>
<p>When asking to get the headers passed to the same callback as the body, it is not possible to accurately separate them again without detailed knowledge about the protocol in use.</p>
<p>Further: the <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> callback is limited to only ever get a maximum of <i>CURL_MAX_WRITE_SIZE</i> bytes passed to it (16KB), while a header can be longer and the <i><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a>(3)</i> supports getting called with headers up to <i>CURL_MAX_HTTP_HEADER</i> bytes big (100KB).</p>
<p>It is often better to use <i><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a>(3)</i> to get the header data separately.</p>
<p>While named confusingly similar, <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> is used to set custom HTTP headers.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http, imap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_HEADER, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3)</p>

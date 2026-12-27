---
title: "CURLOPT_SUPPRESS_CONNECT_HEADERS(3)"
name: "curlopt_suppress_connect_headers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_suppress_connect_headers/"
description: "CURLOPT_SUPPRESS_CONNECT_HEADERS – suppress proxy CONNECT response headers"
---

<p>CURLOPT_SUPPRESS_CONNECT_HEADERS – suppress proxy CONNECT response headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SUPPRESS_CONNECT_HEADERS, long onoff);</code></pre><h2>DESCRIPTION</h2>
<p>When <i><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a>(3)</i> is used and a CONNECT request is made, suppress proxy CONNECT response headers from the user callback functions <i><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>.</p>
<p>Proxy CONNECT response headers can complicate header processing since it is essentially a separate set of headers. You can enable this option to suppress those headers.</p>
<p>For example let's assume an HTTPS URL is to be retrieved via CONNECT. On success there would normally be two sets of headers, and each header line sent to the header function and/or the write function. The data given to the callbacks would look like this:</p>

<pre>HTTP/1.1 200 Connection established
{headers}
...
HTTP/1.1 200 OK
Content-Type: application/json
{headers}
...
{body}
...</pre>
<p>However by enabling this option the CONNECT response headers are suppressed, so the data given to the callbacks would look like this:</p>

<pre>HTTP/1.1 200 OK
Content-Type: application/json
{headers}
...
{body}
...</pre> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_HEADER, 1L);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy.example:3128&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTPPROXYTUNNEL, 1L);
    curl_easy_setopt(curl, CURLOPT_SUPPRESS_CONNECT_HEADERS, 1L);
    result = curl_easy_perform(curl);
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.54.0</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK or an error such as CURLE_UNKNOWN_OPTION.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3)</p>

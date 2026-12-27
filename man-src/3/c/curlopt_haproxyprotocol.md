---
title: "CURLOPT_HAPROXYPROTOCOL(3)"
name: "curlopt_haproxyprotocol"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_haproxyprotocol/"
description: "CURLOPT_HAPROXYPROTOCOL – send HAProxy PROXY protocol v1 header"
---

<p>CURLOPT_HAPROXYPROTOCOL – send HAProxy PROXY protocol v1 header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HAPROXYPROTOCOL,
                          long haproxy_protocol);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells the library to send an HAProxy PROXY protocol v1 header at beginning of the connection. The default action is not to send this header.</p>
<p>This option is primarily useful when sending test requests to a service that expects this header.</p>
<p>Most applications do not need this option.</p> <h2>DEFAULT</h2>
<p>0, do not send any HAProxy PROXY protocol header</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_HAPROXYPROTOCOL, 1L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.60.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3)</p>

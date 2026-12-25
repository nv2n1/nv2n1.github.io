---
title: "curlopt_localport(3)"
name: "curlopt_localport"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_localport/"
description: "curlopt_localport – local port number to use for socket"
---

<p>CURLOPT_LOCALPORT – local port number to use for socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_LOCALPORT, long port);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. This sets the local port number of the socket used for the connection. This can be used in combination with <i><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a>(3)</i> and you are recommended to use <i><a href="/docs/linux/man/3-curlopt_localportrange/">CURLOPT_LOCALPORTRANGE</a>(3)</i> as well when this option is set. Valid port numbers are 1 - 65535.</p> <h2>DEFAULT</h2>
<p>0, disabled - use whatever the system thinks is fine</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_LOCALPORT, 49152L);
    /* and try 20 more ports following that */
    curl_easy_setopt(curl, CURLOPT_LOCALPORTRANGE, 20L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_LOCAL_PORT</b>(3), <b><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_localportrange/">CURLOPT_LOCALPORTRANGE</a></b>(3)</p>

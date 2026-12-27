---
title: "CURLINFO_LOCAL_PORT(3)"
name: "curlinfo_local_port"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_local_port/"
description: "CURLINFO_LOCAL_PORT – latest local port number"
---

<p>CURLINFO_LOCAL_PORT – latest local port number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_LOCAL_PORT, long *portp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the local port number of the most recent connection done with this <b>curl</b> handle.</p>
<p>If the connection was done using QUIC, the port number is a UDP port number, otherwise it is a TCP port number.</p>
<p>If no connection was established or if the protocol does not use ports, -1 is returned.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects quic and tcp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl;
  CURLcode result;
  curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long port;
      result = curl_easy_getinfo(curl, CURLINFO_LOCAL_PORT, &amp;port);
      if(result == CURLE_OK) {
        printf(&quot;We used local port: %ld\n&quot;, port);
      }
    }
    curl_easy_cleanup(curl);
  }
  return 0;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_LOCAL_IP</b>(3), <b>CURLINFO_PRIMARY_PORT</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

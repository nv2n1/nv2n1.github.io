---
title: "CURLINFO_PRIMARY_PORT(3)"
name: "curlinfo_primary_port"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_primary_port/"
description: "CURLINFO_PRIMARY_PORT – last destination port number"
---

<p>CURLINFO_PRIMARY_PORT – last destination port number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PRIMARY_PORT, long *portp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the destination port of the most recent connection done with this <b>curl</b> handle.</p>
<p>This is the destination port of the actual TCP or UDP connection libcurl used. If a proxy was used for the most recent transfer, this is the port number of the proxy, if no proxy was used it is the port number of the most recently accessed URL.</p>
<p>If the connection was done using QUIC, the port number is a UDP port number.</p>
<p>If no connection was established or if the protocol does not use ports, -1 is returned.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long port;
      result = curl_easy_getinfo(curl, CURLINFO_PRIMARY_PORT, &amp;port);
      if(result == CURLE_OK)
        printf(&quot;Connected to remote port: %ld\n&quot;, port);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_LOCAL_PORT</b>(3), <b>CURLINFO_PRIMARY_IP</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

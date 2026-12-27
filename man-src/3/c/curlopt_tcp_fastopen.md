---
title: "CURLOPT_TCP_FASTOPEN(3)"
name: "curlopt_tcp_fastopen"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tcp_fastopen/"
description: "CURLOPT_TCP_FASTOPEN – TCP Fast Open"
---

<p>CURLOPT_TCP_FASTOPEN – TCP Fast Open</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TCP_FASTOPEN, long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter set to 1L to enable or 0 to disable.</p>
<p>TCP Fast Open (RFC 7413) is a mechanism that allows data to be carried in the SYN and SYN-ACK packets and consumed by the receiving end during the initial connection handshake, saving up to one full round-trip time (RTT).</p>
<p>Beware: the TLS session cache does not work when TCP Fast Open is enabled. TCP Fast Open is also known to be problematic on or across certain networks.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tcp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_TCP_FASTOPEN, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>This option is only supported on Linux and macOS 10.11 or later.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.49.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_SSL_FALSESTART</b>(3)</p>

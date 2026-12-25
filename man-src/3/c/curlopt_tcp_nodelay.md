---
title: "curlopt_tcp_nodelay(3)"
name: "curlopt_tcp_nodelay"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tcp_nodelay/"
description: "curlopt_tcp_nodelay – the TCP_NODELAY option"
---

<p>CURLOPT_TCP_NODELAY – the TCP_NODELAY option</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TCP_NODELAY, long nodelay);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long specifying whether the <i>TCP_NODELAY</i> option is to be set or cleared (1L = set, 0 = clear). The option is set by default. This has no effect after the connection has been established.</p>
<p>Setting this option to 1L disables the Nagle algorithm on connections created using this handle. The purpose of this algorithm is to minimize the number of small packets on the network (where &quot;small packets&quot; means TCP segments less than the Maximum Segment Size for the network).</p>
<p>Maximizing the amount of data sent per TCP segment is good because it amortizes the overhead of the send. In some cases small segments may need to be sent without delay. This is less efficient than sending larger amounts of data at a time, and can contribute to congestion on the network if overdone.</p> <h2>DEFAULT</h2>
<p>1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tcp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* leave Nagle enabled */
    curl_easy_setopt(curl, CURLOPT_TCP_NODELAY, 0L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>The default was changed to 1 from 0 in 7.50.2.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.11.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_buffersize/">CURLOPT_BUFFERSIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a></b>(3)</p>

---
title: "CURLOPT_PIPEWAIT(3)"
name: "curlopt_pipewait"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_pipewait/"
description: "CURLOPT_PIPEWAIT – wait for multiplexing"
---

<p>CURLOPT_PIPEWAIT – wait for multiplexing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PIPEWAIT, long wait);</code></pre><h2>DESCRIPTION</h2>
<p>Set <i>wait</i> to 1L to tell libcurl to prefer to wait for a connection to confirm or deny that it can do multiplexing before continuing.</p>
<p>When about to perform a new transfer that allows multiplexing, libcurl checks for existing connections to use. If no such connection exists it immediately continues and creates a fresh new connection to use.</p>
<p>By setting this option to 1 - and having <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i> enabled for the multi handle this transfer is associated with - libcurl instead waits for the connection to reveal if it is possible to multiplex on before it continues. This enables libcurl to much better keep the number of connections to a minimum when using multiplexing protocols.</p>
<p>With this option set, libcurl prefers to wait and reuse an existing connection for multiplexing rather than the opposite: prefer to open a new connection rather than waiting.</p>
<p>The waiting time is as long as it takes for the connection to get up and for libcurl to get the necessary response back that informs it about its protocol and support level.</p> <h2>DEFAULT</h2>
<p>0 (off)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PIPEWAIT, 1L);
    /* now add this easy handle to the multi handle */
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.43.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3)</p>

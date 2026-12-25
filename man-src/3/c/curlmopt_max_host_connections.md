---
title: "curlmopt_max_host_connections(3)"
name: "curlmopt_max_host_connections"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_max_host_connections/"
description: "curlmopt_max_host_connections – max number of connections to a single host"
---

<p>CURLMOPT_MAX_HOST_CONNECTIONS – max number of connections to a single host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_MAX_HOST_CONNECTIONS,
                            long max);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long to indicate <b>max</b>, the maximum amount of simultaneously open connections libcurl may hold a single host (a host being the same as a hostname + port number pair). For each new transfer to the same host, libcurl might open a new connection up to the limit set by <i><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a>(3)</i>. When the limit is reached, new sessions are kept pending until a connection becomes available.</p>
<p>The default <b>max</b> value is 0, unlimited. This set limit is also used for proxy connections, and then the proxy is considered to be the host for which this limit counts.</p>
<p>When more transfers are added to the multi handle than what can be performed due to the set limit, they are queued up waiting for their chance.</p>
<p>While a transfer is queued up internally waiting for a connection, the <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i> timeout is counted inclusive of the waiting time, meaning that if you set a too narrow timeout the transfer might never even start before it times out. The <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i> time is also similarly still treated as a per-connect timeout and might expire even before making a new connection is permitted.</p>
<p>Changing this value while there are transfers in progress is possible. The new value is then used the next time checks are performed. Lowering the value does not close down any active transfers, it prevents new ones from being made.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* do no more than 2 connections per host */
  curl_multi_setopt(m, CURLMOPT_MAX_HOST_CONNECTIONS, 2L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.30.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a></b>(3)</p>

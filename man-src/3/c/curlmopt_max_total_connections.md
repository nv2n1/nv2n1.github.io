---
title: "curlmopt_max_total_connections(3)"
name: "curlmopt_max_total_connections"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_max_total_connections/"
description: "curlmopt_max_total_connections – max simultaneously open connections"
---

<p>CURLMOPT_MAX_TOTAL_CONNECTIONS – max simultaneously open connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_MAX_TOTAL_CONNECTIONS,
                            long amount);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long for the <b>amount</b>. The set number is used as the maximum number of simultaneously open connections in total using this multi handle. For each new session, libcurl might open a new connection up to the limit set by <i><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i> is enabled, libcurl can try multiplexing if the host is capable of it.</p>
<p>When more transfers are added to the multi handle than what can be performed due to the set limit, they get queued up waiting for their chance.</p>
<p>While a transfer is queued up internally waiting for a connection, the <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i> timeout is counted inclusive of the waiting time, meaning that if you set a too narrow timeout the transfer might never even start before it times out. The <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i> time is also similarly still treated as a per-connect timeout and might expire even before making a new connection is permitted.</p>
<p>Changing this value while there are transfers in progress is possible. The new value is then used the next time checks are performed. Lowering the value does not close down any active transfers, it prevents new ones from being made.</p> <h2>DEFAULT</h2>
<p>0, which means that there is no limit. It is then controlled by the number of easy handles added concurrently and how much multiplexing is being done.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* never do more than 15 connections */
  curl_multi_setopt(m, CURLMOPT_MAX_TOTAL_CONNECTIONS, 15L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.30.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a></b>(3)</p>

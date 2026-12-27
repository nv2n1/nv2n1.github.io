---
title: "curl_easy_upkeep(3)"
name: "curl_easy_upkeep"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_upkeep/"
description: "curl_easy_upkeep – keep existing connections alive"
---

<p>curl_easy_upkeep – keep existing connections alive</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_upkeep(CURL *handle);</code></pre><h2>DESCRIPTION</h2>
<p>Some protocols have &quot;connection upkeep&quot; mechanisms. These mechanisms usually send some traffic on existing connections in order to keep them alive; this can prevent connections from being closed due to overzealous firewalls, for example.</p>
<p>For HTTP/2 we have an upkeep mechanism: when the connection upkeep interval is exceeded and <i>curl_easy_upkeep(3)</i> is called, an HTTP/2 PING frame is sent on the connection.</p>
<p>For MQTT the upkeep interval defines when to send ping requests to prevent the server from disconnecting.</p>
<p>This function must be explicitly called in order to perform the upkeep work. The connection upkeep interval is set with <i>CURLOPT_UPKEEP_INTERVAL_MS(3)</i>.</p>
<p>If you call this function on an easy handle that uses a shared connection cache then upkeep is performed on the connections in that cache, even if those connections were never used by the easy handle. (Added in 8.10.0)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    /* Make a connection to an HTTP/2 server. */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Set the interval to 30000ms / 30s */
    curl_easy_setopt(curl, CURLOPT_UPKEEP_INTERVAL_MS, 30000L);
    curl_easy_perform(curl);
    /* Perform more work here. */
    /* While the connection is being held open, curl_easy_upkeep() can be
       called. If curl_easy_upkeep() is called and the time since the last
       upkeep exceeds the interval, then an HTTP/2 PING is sent. */
    curl_easy_upkeep(curl);
    /* Perform more work here. */
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepidle/">CURLOPT_TCP_KEEPIDLE</a></b>(3)</p>

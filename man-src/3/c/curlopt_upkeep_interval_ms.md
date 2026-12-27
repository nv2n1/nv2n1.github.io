---
title: "CURLOPT_UPKEEP_INTERVAL_MS(3)"
name: "curlopt_upkeep_interval_ms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_upkeep_interval_ms/"
description: "CURLOPT_UPKEEP_INTERVAL_MS – connection upkeep interval"
---

<p>CURLOPT_UPKEEP_INTERVAL_MS – connection upkeep interval</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_UPKEEP_INTERVAL_MS,
                          long upkeep_interval_ms);</code></pre><h2>DESCRIPTION</h2>
<p>Some protocols have &quot;connection upkeep&quot; mechanisms. These mechanisms usually send some traffic on existing connections in order to keep them alive; this can prevent connections from being closed due to overzealous firewalls, for example.</p>
<p>The user needs to explicitly call <i>curl_easy_upkeep(3)</i> in order to perform the upkeep work.</p>
<p>Currently the only protocol with a connection upkeep mechanism is HTTP/2: when the connection upkeep interval is exceeded and <i>curl_easy_upkeep(3)</i> is called, an HTTP/2 PING frame is sent on the connection.</p> <h2>DEFAULT</h2>
<p>CURL_UPKEEP_INTERVAL_DEFAULT (currently defined as 60000L, which is 60 seconds)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* Make a connection to an HTTP/2 server. */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Set the interval to 30000ms / 30s */
    curl_easy_setopt(curl, CURLOPT_UPKEEP_INTERVAL_MS, 30000L);
    result = curl_easy_perform(curl);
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
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a></b>(3)</p>

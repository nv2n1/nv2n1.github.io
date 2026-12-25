---
title: "curlopt_dns_cache_timeout(3)"
name: "curlopt_dns_cache_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_dns_cache_timeout/"
description: "curlopt_dns_cache_timeout – life-time for DNS cache entries"
---

<p>CURLOPT_DNS_CACHE_TIMEOUT – life-time for DNS cache entries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DNS_CACHE_TIMEOUT, long age);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long, this sets the timeout in seconds. Name resolve results are kept in memory and used for this number of seconds. Set to zero to completely disable caching, or set to -1 to make the cached entries remain forever. By default, libcurl caches this info for 60 seconds.</p>
<p>We recommend users not to tamper with this option unless strictly necessary. If you do, be careful of using large values that can make the cache size grow significantly if many different hostnames are used within that timeout period.</p>
<p>The name resolve functions of various libc implementations do not re-read name server information unless explicitly told so (for example, by calling <i><a href="/docs/linux/man/3-res_init/">res_init</a>(3)</i>). This may cause libcurl to keep using the older server even if DHCP has updated the server info, and this may look like a DNS cache issue to the casual libcurl-app user.</p>
<p>DNS entries have a &quot;TTL&quot; property but libcurl does not use that. This DNS cache timeout is entirely speculative that a name resolves to the same address for a small amount of time into the future.</p>
<p>libcurl prunes entries from the DNS cache if it exceeds 30,000 entries no matter which timeout value is used. (Added in version 8.1.0)</p>
<p>Since curl 8.16.0, failed name resolves are stored in the DNS cache for half the set timeout period.</p> <h2>DEFAULT</h2>
<p>60</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* only reuse addresses for a short time */
    curl_easy_setopt(curl, CURLOPT_DNS_CACHE_TIMEOUT, 2L);
    result = curl_easy_perform(curl);
    /* in this second request, the cache is not be used if more than
       two seconds have passed since the previous name resolve */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_NETWORK_CHANGED</b>(3), <b><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_servers/">CURLOPT_DNS_SERVERS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_use_global_cache/">CURLOPT_DNS_USE_GLOBAL_CACHE</a></b>(3), <b>CURLOPT_MAXAGE_CONN</b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>

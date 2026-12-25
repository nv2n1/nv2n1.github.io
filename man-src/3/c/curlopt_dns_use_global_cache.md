---
title: "curlopt_dns_use_global_cache(3)"
name: "curlopt_dns_use_global_cache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_dns_use_global_cache/"
description: "curlopt_dns_use_global_cache – global DNS cache"
---

<p>CURLOPT_DNS_USE_GLOBAL_CACHE – global DNS cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DNS_USE_GLOBAL_CACHE,
                          long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Has no function since 7.62.0. Do not use.</p>
<p>Pass a long. If the <i>enable</i> value is 1, it tells curl to use a global DNS cache that survives between easy handle creations and deletions. This is not thread-safe and this uses a global variable.</p>
<p>See <i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i> and <i><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a>(3)</i> for the correct way to share DNS cache between transfers.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* switch off the use of a global, thread-unsafe, cache */
    curl_easy_setopt(curl, CURLOPT_DNS_USE_GLOBAL_CACHE, 0L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}
</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.11.1. Functionality removed in 7.62.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a></b>(3)</p>

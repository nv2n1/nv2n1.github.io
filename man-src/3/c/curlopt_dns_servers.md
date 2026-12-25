---
title: "curlopt_dns_servers(3)"
name: "curlopt_dns_servers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_dns_servers/"
description: "curlopt_dns_servers – DNS servers to use"
---

<p>CURLOPT_DNS_SERVERS – DNS servers to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DNS_SERVERS, char *servers);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer that is the list of DNS servers to be used instead of the system default. The format of the dns servers option is:</p>

<pre>host[:port][,host[:port]]...</pre>
<p>For example:</p>

<pre>192.168.1.100,192.168.1.101,3.4.5.6</pre>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_DNS_SERVERS,
                     &quot;192.168.1.100:53,192.168.1.101&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>This option requires that libcurl was built with a resolver backend that supports this operation. The c-ares backend is the only such one.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.24.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_local_ip4/">CURLOPT_DNS_LOCAL_IP4</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_local_ip6/">CURLOPT_DNS_LOCAL_IP6</a></b>(3)</p>

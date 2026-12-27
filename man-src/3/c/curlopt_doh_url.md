---
title: "CURLOPT_DOH_URL(3)"
name: "curlopt_doh_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_doh_url/"
description: "CURLOPT_DOH_URL – provide the DNS-over-HTTPS URL"
---

<p>CURLOPT_DOH_URL – provide the DNS-over-HTTPS URL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DOH_URL, char *URL);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in a pointer to a <i>URL</i> for the DoH server to use for name resolving. The parameter should be a char pointer to a null-terminated string which must be a valid and correct HTTPS URL.</p>
<p>libcurl does not validate the syntax or use this variable until the transfer is issued. Even if you set a crazy value here, <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> still returns <i>CURLE_OK</i>.</p>
<p>curl sends POST requests to the given DNS-over-HTTPS URL.</p>
<p>To find the DoH server itself, which might be specified using a name, libcurl uses the default name lookup function. You can bootstrap that by providing the address for the DoH server with <i><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a>(3)</i>.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>INHERIT OPTIONS</h2>
<p>DoH lookups use SSL and some SSL settings from your transfer are inherited, like <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i>.</p>
<p>The hostname and peer certificate verification settings are not inherited but can be controlled separately via <i>CURLOPT_DOH_SSL_VERIFYHOST(3)</i> and <i>CURLOPT_DOH_SSL_VERIFYPEER(3)</i>.</p>
<p>A set <i><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a>(3)</i> callback is not inherited.</p> <h2>KNOWN BUGS</h2>
<p>Even when DoH is set to be used with this option, there are still some name resolves that are performed without it, using the default name resolver mechanism. This includes name resolves done for <i><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a>(3)</i>, <i><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a>(3)</i>, a proxy type set to <b>CURLPROXY_SOCKS4</b> or <b>CURLPROXY_SOCKS5</b> and probably some more.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_DOH_URL, &quot;https://dns.example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>Note that <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> does immediately parse the given string so when given a bad DoH URL, libcurl might not detect the problem until it later tries to resolve a name with it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3)</p>

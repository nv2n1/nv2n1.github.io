---
title: "curlopt_dns_local_ip4(3)"
name: "curlopt_dns_local_ip4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_dns_local_ip4/"
description: "curlopt_dns_local_ip4 – IPv4 address to bind DNS resolves to"
---

<p>CURLOPT_DNS_LOCAL_IP4 – IPv4 address to bind DNS resolves to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DNS_LOCAL_IP4, char *address);</code></pre><h2>DESCRIPTION</h2>
<p>Set the local IPv4 <i>address</i> that the resolver should bind to. The argument should be of type char * and contain a single numerical IPv4 address as a string. Set this option to NULL to use the default setting (do not bind to a specific IP address).</p>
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
    curl_easy_setopt(curl, CURLOPT_DNS_LOCAL_IP4, &quot;192.168.0.14&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>This option requires that libcurl was built with a resolver backend that supports this operation. The c-ares backend is the only such one.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.33.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dns_interface/">CURLOPT_DNS_INTERFACE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_local_ip6/">CURLOPT_DNS_LOCAL_IP6</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_servers/">CURLOPT_DNS_SERVERS</a></b>(3)</p>

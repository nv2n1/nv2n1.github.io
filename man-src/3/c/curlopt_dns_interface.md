---
title: "curlopt_dns_interface(3)"
name: "curlopt_dns_interface"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_dns_interface/"
description: "curlopt_dns_interface – interface to speak DNS over"
---

<p>CURLOPT_DNS_INTERFACE – interface to speak DNS over</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DNS_INTERFACE, char *ifname);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter. Set the name of the network interface that the DNS resolver should bind to. This must be an interface name (not an address). Set this option to NULL to use the default setting (do not bind to a specific interface).</p>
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
    curl_easy_setopt(curl, CURLOPT_DNS_INTERFACE, &quot;eth0&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>This option requires that libcurl was built with a resolver backend that supports this operation. The c-ares backend is the only such one.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.33.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dns_local_ip4/">CURLOPT_DNS_LOCAL_IP4</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_local_ip6/">CURLOPT_DNS_LOCAL_IP6</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_servers/">CURLOPT_DNS_SERVERS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a></b>(3)</p>

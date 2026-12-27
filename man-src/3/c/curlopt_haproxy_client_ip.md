---
title: "CURLOPT_HAPROXY_CLIENT_IP(3)"
name: "curlopt_haproxy_client_ip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_haproxy_client_ip/"
description: "CURLOPT_HAPROXY_CLIENT_IP – set HAProxy PROXY protocol client IP"
---

<p>CURLOPT_HAPROXY_CLIENT_IP – set HAProxy PROXY protocol client IP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HAPROXY_CLIENT_IP,
                          char *client_ip);</code></pre><h2>DESCRIPTION</h2>
<p>When this parameter is set to a valid IPv4 or IPv6 numerical address in its printable ASCII string version, the library sends this as the client address in the HAProxy PROXY protocol v1 header at beginning of the connection.</p>
<p>The client address is reported upstream as the source <i>and</i> destination address of the non-existing client connection (since 8.20.0).</p>
<p>This option is an alternative to <i>CURLOPT_HAPROXYPROTOCOL(3)</i> as that one cannot use a specified address.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>As with most libcurl options, the user of this option must make sure that the <i>correct</i> data (address) is passed on. libcurl does little to no verification.</p>
<p>Note that if you want to send a <i>different</i> HAProxy client IP in a subsequent request, you need to make sure that it is done over a fresh connection as libcurl does not send it again while reusing connections.</p> <h2>DEFAULT</h2>
<p>NULL, no HAProxy header is sent</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_HAPROXY_CLIENT_IP, &quot;1.1.1.1&quot;);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.2.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HAPROXYPROTOCOL</b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3)</p>

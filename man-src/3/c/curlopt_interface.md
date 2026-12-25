---
title: "curlopt_interface(3)"
name: "curlopt_interface"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_interface/"
description: "curlopt_interface – source interface for outgoing traffic"
---

<p>CURLOPT_INTERFACE – source interface for outgoing traffic</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_INTERFACE, char *interface);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter. This sets the <i>interface</i> name to use as outgoing network interface. The name can be an interface name, an IP address, or a hostname. If you prefer one of these, you can use the following special prefixes:</p>
<p>* <i>if!&lt;name&gt;</i> - Interface name * <i>host!&lt;name&gt;</i> - IP address or hostname * <i>ifhost!&lt;interface&gt;!&lt;host&gt;</i> - Interface name and IP address or hostname</p>
<p>If <i>if!</i> or <i>ifhost!</i> is specified but the parameter does not match an existing interface, <i>CURLE_INTERFACE_FAILED</i> is returned from the libcurl function used to perform the transfer.</p>
<p>libcurl does not support using network interface names for this option on Windows.</p>
<p>We strongly advise against specifying the interface with a hostname, as it causes libcurl to do a blocking name resolve call to retrieve the IP address. That name resolve operation does <b>not</b> use DNS-over-HTTPS even if <i>CURLOPT_DOH_URL(3)</i> is set.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL, use whatever the TCP stack finds suitable</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_INTERFACE, &quot;eth0&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>The <i>if!</i> and <i>host!</i> syntax was added in 7.24.0.</p>
<p>The <i>ifhost!</i> syntax was added in 8.9.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_localport/">CURLOPT_LOCALPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a></b>(3)</p>

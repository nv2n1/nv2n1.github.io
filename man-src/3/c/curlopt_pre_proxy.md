---
title: "CURLOPT_PRE_PROXY(3)"
name: "curlopt_pre_proxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_pre_proxy/"
description: "CURLOPT_PRE_PROXY – pre-proxy host to use"
---

<p>CURLOPT_PRE_PROXY – pre-proxy host to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PRE_PROXY, char *preproxy);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <i>preproxy</i> to use for the upcoming request. The parameter should be a char * to a null-terminated string holding the hostname or dotted numerical IP address. A numerical IPv6 address must be written within [brackets].</p>
<p>To specify port number in this string, append :[port] to the end of the host name. The proxy's port number may optionally be specified with the separate option <i><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a>(3)</i>. If not specified, libcurl defaults to using port 1080 for proxies.</p>
<p>A pre proxy is a SOCKS proxy that curl connects to before it connects to the HTTP(S) proxy specified in the <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i> option. The pre proxy can only be a SOCKS proxy.</p>
<p>The pre proxy string should be prefixed with [scheme]:// to specify which kind of socks is used. Use socks4://, socks4a://, socks5:// or socks5h:// (the last one to enable socks5 and asking the proxy to do the resolving, also known as <i>CURLPROXY_SOCKS5_HOSTNAME</i> type) to request the specific SOCKS version to be used. Otherwise SOCKS4 is used as default.</p>
<p>Setting the pre proxy string to &quot;&quot; (an empty string) explicitly disables the use of a pre proxy.</p>
<p>When you set a hostname to use, do not assume that there is any particular single port number used widely for proxies. Specify it.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_PRE_PROXY, &quot;socks4://socks-proxy:1080&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy:80&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3)</p>

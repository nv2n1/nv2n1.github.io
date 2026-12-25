---
title: "curlopt_proxy(3)"
name: "curlopt_proxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy/"
description: "curlopt_proxy – proxy to use"
---

<p>CURLOPT_PROXY – proxy to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY, char *proxy);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <i>proxy</i> to use for transfers with this easy handle. The parameter should be a char * to a null-terminated string holding the hostname or dotted numerical IP address. A numerical IPv6 address must be written within [brackets].</p>
<p>To specify port number in this string, append :[port] to the end of the host name. The proxy's port number may optionally (but discouraged) be specified with the separate option <i><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a>(3)</i>. If not specified, libcurl defaults to using port 1080 for proxies.</p>
<p>The proxy string may be prefixed with [scheme]:// to specify which kind of proxy is used.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<dl> 
<dt>http://</dt> 
<dd>HTTP Proxy. Default when no scheme or proxy type is specified.</dd> 
<dt>https://</dt> 
<dd>HTTPS Proxy. (with OpenSSL, GnuTLS, mbedTLS, Rustls, Schannel or wolfSSL.) <p>This uses HTTP/1 by default. Setting <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i> to <b>CURLPROXY_HTTPS2</b> allows libcurl to negotiate using HTTP/2 with proxy.</p> </dd> 
<dt>socks4://</dt> 
<dd>SOCKS4 Proxy.</dd> 
<dt>socks4a://</dt> 
<dd>SOCKS4a Proxy. Proxy resolves URL hostname.</dd> 
<dt>socks5://</dt> 
<dd>SOCKS5 Proxy.</dd> 
<dt>socks5h://</dt> 
<dd>SOCKS5 Proxy. Proxy resolves URL hostname.</dd>
</dl>
<p>Without a scheme prefix, <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i> can be used to specify which kind of proxy the string identifies.</p>
<p>When you tell the library to use an HTTP proxy, libcurl transparently converts operations to HTTP even if you specify an FTP URL etc. This may have an impact on what other features of the library you can use, such as <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i> and similar FTP specifics that do not work unless you tunnel through the HTTP proxy. Such tunneling is activated with <i><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a>(3)</i>.</p>
<p>Setting the proxy string to &quot;&quot; (an empty string) explicitly disables the use of a proxy, even if there is an environment variable set for it.</p>
<p>Unix domain sockets are supported for SOCKS proxies. Set <i>localhost</i> for the host part and append the absolute path to the domain socket. For example: <i>socks5h://localhost/path/to/socket.sock</i></p>
<p>When you set a hostname to use, do not assume that there is any particular single port number used widely for proxies. Specify it.</p>
<p>When a proxy is used, the active FTP mode as set with <i>CUROPT_FTPPORT(3)</i>, cannot be used.</p>
<p>Doing FTP over an HTTP proxy without <i><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a>(3)</i> set makes libcurl do HTTP with an FTP URL over the proxy. For such transfers, common FTP specific options do not work, for example <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</p> <h2>Authentication</h2>
<p>The proxy can also be specified with its associated credentials like for ordinary URLs in the style: <i>scheme://username:password@hostname</i></p>
<p>Alternatively, set them using <i><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_proxypassword/">CURLOPT_PROXYPASSWORD</a>(3)</i>.</p> <h2>Environment variables</h2>
<p>libcurl respects the proxy environment variables named <b>http_proxy</b>, <b>ftp_proxy</b>, <b>sftp_proxy</b> etc. If set, libcurl uses the specified proxy for that URL scheme. For an &quot;FTP://&quot; URL, the <b>ftp_proxy</b> is considered. <b>all_proxy</b> is used if no protocol specific proxy was set.</p>
<p>If <b>no_proxy</b> (or <b>NO_PROXY</b>) is set, it is the exact equivalent of setting the <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i> option.</p>
<p>The <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i> options override environment variables.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy.example:80&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Since 7.14.1 the proxy environment variable names can include the protocol scheme.</p>
<p>Since 7.21.7 the proxy string supports the socks protocols as &quot;schemes&quot;.</p>
<p>Since 7.50.2, unsupported schemes in proxy strings cause libcurl to return error.</p>
<p>Since 7.52.0, it supports HTTPS proxy for OpenSSL.</p>
<p>Since 7.87.0, it supports HTTPS proxy for GnuTLS, for mbedTLS, Rustls, Schannel and wolfSSL.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b>CURLOPT_PRE_PROXY</b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

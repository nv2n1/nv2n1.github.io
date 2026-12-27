---
title: "CURLOPT_SOCKS5_AUTH(3)"
name: "curlopt_socks5_auth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_socks5_auth/"
description: "CURLOPT_SOCKS5_AUTH – methods for SOCKS5 proxy authentication"
---

<p>CURLOPT_SOCKS5_AUTH – methods for SOCKS5 proxy authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SOCKS5_AUTH, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter, which is set to a bitmask, to tell libcurl which authentication method(s) are allowed for SOCKS5 proxy authentication. The only supported flags are <i>CURLAUTH_BASIC</i>, which allows username/password authentication, <i>CURLAUTH_GSSAPI</i>, which allows GSS-API authentication, and <i>CURLAUTH_NONE</i>, which allows no authentication. Set the actual username and password with the <i><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a>(3)</i> option.</p>
<p>The specific socks authentication method is an <i>access property</i>, it does not change the security context. This means that this option changes how the connection and access to the proxy happens when a connection is setup, but it does not affect which proxy connections libcurl can reuse. libcurl may reuse a connection that was set up with a different socks authentication method. Proxy connection reuse still depends on other properties matching, such as the protocol, proxy hostname, port number, credentials and other settings that affect the connection.</p> <h2>DEFAULT</h2>
<p>CURLAUTH_BASIC | CURLAUTH_GSSAPI</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* request to use a SOCKS5 proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;socks5://user:pass@myproxy.com&quot;);
    /* enable username/password authentication only */
    curl_easy_setopt(curl, CURLOPT_SOCKS5_AUTH, CURLAUTH_BASIC);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLAUTH_</b>* macros became <i>long</i> types in 7.26.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.55.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

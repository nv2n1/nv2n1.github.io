---
title: "curlopt_noproxy(3)"
name: "curlopt_noproxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_noproxy/"
description: "curlopt_noproxy – disable proxy use for specific hosts"
---

<p>CURLOPT_NOPROXY – disable proxy use for specific hosts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_NOPROXY, char *noproxy);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string. The string consists of a comma separated list of hostnames that do not require a proxy to get reached, even if one is specified. The only wildcard available is a single * character, which matches all hosts, and effectively disables the proxy. Each name in this list is matched as either a domain which contains the hostname, or the hostname itself. For example, &quot;ample.com&quot; would match ample.com, ample.com:80, and www.ample.com, but not www.example.com or ample.com.org.</p>
<p>Setting the <i>noproxy</i> string to &quot;&quot; (an empty string) explicitly enables the proxy for all hostnames, even if there is an environment variable set for it.</p>
<p>Enter IPv6 numerical addresses in the list of hostnames without enclosing brackets:</p>

<pre>&quot;example.com,::1,localhost&quot;</pre>
<p>IP addresses specified to this option can be provided using CIDR notation: an appended slash and number specifies the number of &quot;network bits&quot; out of the address to use in the comparison. For example &quot;192.168.0.0/16&quot; would match all addresses starting with &quot;192.168&quot;.</p>
<p>To use international hostnames in this list, add the punycode version of the hostname.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>Environment variables</h2>
<p>If there is an environment variable called <b>no_proxy</b> (or <b>NO_PROXY</b>), it is used if the <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i> option is not set. It works exactly the same way.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* accept various URLs */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* use this proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy.example:80&quot;);
    /* ... but make sure this hostname is not proxied */
    curl_easy_setopt(curl, CURLOPT_NOPROXY, &quot;www.example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>CIDR format support was added in 7.86.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3)</p>

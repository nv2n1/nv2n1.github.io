---
title: "curlopt_proxyuserpwd(3)"
name: "curlopt_proxyuserpwd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxyuserpwd/"
description: "curlopt_proxyuserpwd – username and password to use for proxy authentication"
---

<p>CURLOPT_PROXYUSERPWD – username and password to use for proxy authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYUSERPWD, char *userpwd);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should be [username]:[password] to use for the connection to the HTTP proxy. Both the name and the password are URL decoded before used, so to include for example a colon in the username you should encode it as %3A. (This is different to how <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i> is used - beware.)</p>
<p>Use <i><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a>(3)</i> to specify the authentication method.</p>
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
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://localhost:8080&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYUSERPWD, &quot;clark%20kent:superman&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxypassword/">CURLOPT_PROXYPASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a></b>(3)</p>

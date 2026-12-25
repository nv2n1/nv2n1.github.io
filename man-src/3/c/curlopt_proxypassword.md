---
title: "curlopt_proxypassword(3)"
name: "curlopt_proxypassword"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxypassword/"
description: "curlopt_proxypassword – password to use with proxy authentication"
---

<p>CURLOPT_PROXYPASSWORD – password to use with proxy authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYPASSWORD, char *pwd);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should be pointing to the null-terminated password to use for authentication with the proxy.</p>
<p>The <i><a href="/docs/linux/man/3-curlopt_proxypassword/">CURLOPT_PROXYPASSWORD</a>(3)</i> option should be used in conjunction with the <i><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a>(3)</i> option.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>blank</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://localhost:8080&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYUSERNAME, &quot;mrsmith&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYPASSWORD, &quot;qwerty&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a></b>(3)</p>

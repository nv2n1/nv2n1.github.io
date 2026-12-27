---
title: "CURLOPT_PROXY_TLSAUTH_USERNAME(3)"
name: "curlopt_proxy_tlsauth_username"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_tlsauth_username/"
description: "CURLOPT_PROXY_TLSAUTH_USERNAME – username to use for proxy TLS authentication"
---

<p>CURLOPT_PROXY_TLSAUTH_USERNAME – username to use for proxy TLS authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_TLSAUTH_USERNAME,
                          char *user);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should point to the null-terminated username to use for the HTTPS proxy TLS authentication method specified with the <i>CURLOPT_PROXY_TLSAUTH_TYPE(3)</i> option. Requires that the <i>CURLOPT_PROXY_TLSAUTH_PASSWORD(3)</i> option also be set.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS and OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_TLSAUTH_TYPE, &quot;SRP&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_TLSAUTH_USERNAME, &quot;user&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_TLSAUTH_PASSWORD, &quot;secret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_TLSAUTH_PASSWORD</b>(3), <b>CURLOPT_PROXY_TLSAUTH_TYPE</b>(3), <b><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tlsauth_type/">CURLOPT_TLSAUTH_TYPE</a></b>(3)</p>

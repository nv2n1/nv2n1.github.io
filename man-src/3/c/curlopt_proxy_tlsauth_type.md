---
title: "CURLOPT_PROXY_TLSAUTH_TYPE(3)"
name: "curlopt_proxy_tlsauth_type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_tlsauth_type/"
description: "CURLOPT_PROXY_TLSAUTH_TYPE – HTTPS proxy TLS authentication methods"
---

<p>CURLOPT_PROXY_TLSAUTH_TYPE – HTTPS proxy TLS authentication methods</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_TLSAUTH_TYPE,
                          char *type);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the method of the TLS authentication used for the HTTPS connection. Supported method is &quot;SRP&quot;.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore to internal default.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<dl> 
<dt>SRP</dt> 
<dd>TLS-SRP authentication. Secure Remote Password authentication for TLS is defined in RFC 5054 and provides mutual authentication if both sides have a shared secret. To use TLS-SRP, you must also set the <i>CURLOPT_PROXY_TLSAUTH_USERNAME(3)</i> and <i>CURLOPT_PROXY_TLSAUTH_PASSWORD(3)</i> options.</dd>
</dl> <h2>DEFAULT</h2>
<p>blank</p> <h2>PROTOCOLS</h2>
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
<p><b>CURLOPT_PROXY_TLSAUTH_PASSWORD</b>(3), <b>CURLOPT_PROXY_TLSAUTH_USERNAME</b>(3), <b><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tlsauth_username/">CURLOPT_TLSAUTH_USERNAME</a></b>(3)</p>

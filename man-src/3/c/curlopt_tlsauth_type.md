---
title: "curlopt_tlsauth_type(3)"
name: "curlopt_tlsauth_type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tlsauth_type/"
description: "curlopt_tlsauth_type – TLS authentication methods"
---

<p>CURLOPT_TLSAUTH_TYPE – TLS authentication methods</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TLSAUTH_TYPE, char *type);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the method of the TLS authentication. Supported method is &quot;SRP&quot;.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore to internal default.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<dl> 
<dt>SRP</dt> 
<dd>TLS-SRP authentication. Secure Remote Password authentication for TLS is defined in RFC 5054 and provides mutual authentication if both sides have a shared secret. To use TLS-SRP, you must also set the <i><a href="/docs/linux/man/3-curlopt_tlsauth_username/">CURLOPT_TLSAUTH_USERNAME</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a>(3)</i> options. <p>TLS-SRP does not work with TLS 1.3.</p> </dd>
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
    curl_easy_setopt(curl, CURLOPT_TLSAUTH_TYPE, &quot;SRP&quot;);
    curl_easy_setopt(curl, CURLOPT_TLSAUTH_USERNAME, &quot;user&quot;);
    curl_easy_setopt(curl, CURLOPT_TLSAUTH_PASSWORD, &quot;secret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tlsauth_username/">CURLOPT_TLSAUTH_USERNAME</a></b>(3)</p>

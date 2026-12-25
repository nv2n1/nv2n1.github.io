---
title: "curlopt_sslcerttype(3)"
name: "curlopt_sslcerttype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslcerttype/"
description: "curlopt_sslcerttype – type of client SSL certificate"
---

<p>CURLOPT_SSLCERTTYPE – type of client SSL certificate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLCERTTYPE, char *type);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the format of your certificate.</p>
<p>Supported formats are &quot;PEM&quot; and &quot;DER&quot;, except with Schannel. OpenSSL and Schannel support &quot;P12&quot; for PKCS#12-encoded files. GnuTLS supports P12 starting with curl 8.11.0.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL restores back to internal default.</p> <h2>DEFAULT</h2>
<p>&quot;PEM&quot;</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERT, &quot;client.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERTTYPE, &quot;PEM&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLKEY, &quot;key.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>

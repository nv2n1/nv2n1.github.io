---
title: "curlopt_sslkey(3)"
name: "curlopt_sslkey"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslkey/"
description: "curlopt_sslkey – private key file for TLS and SSL client cert"
---

<p>CURLOPT_SSLKEY – private key file for TLS and SSL client cert</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLKEY, char *keyfile);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the filename of your private key. The default format is &quot;PEM&quot; and can be changed with <i><a href="/docs/linux/man/3-curlopt_sslkeytype/">CURLOPT_SSLKEYTYPE</a>(3)</i>.</p>
<p>(Windows) This option is ignored by the Schannel SSL backend because it expects the private key to be already present in the key-chain or PKCS#12 file containing the certificate.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL, Rustls, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERT, &quot;client.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLKEY, &quot;key.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkeytype/">CURLOPT_SSLKEYTYPE</a></b>(3), <b>CURLOPT_SSLKEY_BLOB</b>(3)</p>

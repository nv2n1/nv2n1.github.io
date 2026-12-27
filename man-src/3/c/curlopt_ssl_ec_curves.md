---
title: "CURLOPT_SSL_EC_CURVES(3)"
name: "curlopt_ssl_ec_curves"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_ec_curves/"
description: "CURLOPT_SSL_EC_CURVES – key exchange curves"
---

<p>CURLOPT_SSL_EC_CURVES – key exchange curves</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_EC_CURVES, char *list);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a string as parameter with a colon delimited list of Elliptic curve (EC) algorithms. This option defines the client's key exchange algorithms in the SSL handshake (if the SSL backend libcurl is built to use supports it).</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore back to internal default.</p> <h2>DEFAULT</h2>
<p>&quot;&quot;, embedded in SSL backend</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSL_EC_CURVES, &quot;X25519:P-521&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.73.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a></b>(3), <b>CURLOPT_TLS13_CIPHERS</b>(3)</p>

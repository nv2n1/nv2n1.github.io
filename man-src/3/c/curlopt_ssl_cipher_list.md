---
title: "curlopt_ssl_cipher_list(3)"
name: "curlopt_ssl_cipher_list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_cipher_list/"
description: "curlopt_ssl_cipher_list – ciphers to use for TLS"
---

<p>CURLOPT_SSL_CIPHER_LIST – ciphers to use for TLS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_CIPHER_LIST, char *list);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer, pointing to a null-terminated string holding the list of cipher suites to use for the TLS 1.2 (1.1, 1.0) connection. The list must be syntactically correct, it consists of one or more cipher suite strings separated by colons.</p>
<p>For setting TLS 1.3 ciphers see <i>CURLOPT_TLS13_CIPHERS(3)</i>.</p>
<p>A valid example of a cipher list with OpenSSL is:</p>
<pre>&quot;ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:&quot;
&quot;ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305&quot;</pre>
<p>For Schannel, you can use this option to set algorithms but not specific cipher suites. Refer to the ciphers lists document for algorithms.</p>
<p>GnuTLS has the concept of a [priority string](https://gnutls.org/manual/html_node/Priority-Strings.html) which has its own syntax and keywords. The string set via <i><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a>(3)</i> directly influences the priority setting.</p>
<p>Find more details about cipher lists on this URL:</p>
<p> <br/> https://curl.se/docs/ssl-ciphers.html</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL, use built-in list</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Rustls, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSL_CIPHER_LIST,
                     &quot;ECDHE-ECDSA-CHACHA20-POLY1305:&quot;
                     &quot;ECDHE-RSA-CHACHA20-POLY1305&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>OpenSSL support added in 7.9. wolfSSL support added in 7.53.0. Schannel support added in 7.61.0. mbedTLS support added in 8.8.0. Rustls support added in 8.10.0.</p>
<p>Since curl 8.10.0 returns CURLE_NOT_BUILT_IN when not supported.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_SSL_CIPHER_LIST</b>(3), <b>CURLOPT_PROXY_TLS13_CIPHERS</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b>CURLOPT_TLS13_CIPHERS</b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>

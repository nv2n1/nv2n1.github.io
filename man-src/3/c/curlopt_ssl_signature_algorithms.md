---
title: "CURLOPT_SSL_SIGNATURE_ALGORITHMS(3)"
name: "curlopt_ssl_signature_algorithms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_signature_algorithms/"
description: "CURLOPT_SSL_SIGNATURE_ALGORITHMS – signature algorithms to use for TLS"
---

<p>CURLOPT_SSL_SIGNATURE_ALGORITHMS – signature algorithms to use for TLS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_SIGNATURE_ALGORITHMS, char *list);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer, pointing to a null-terminated string holding the list of signature algorithms to use for the TLS connection. The list must be syntactically correct, it consists of one or more signature algorithm strings separated by colons.</p>
<p>A valid example of a signature algorithms list with OpenSSL is:</p>
<pre>&quot;DSA+SHA256:rsa_pss_pss_sha256&quot;</pre>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>Works with OpenSSL and its BoringSSL fork (added in 8.14.0).</p> <h2>DEFAULT</h2>
<p>NULL, use built-in list</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSL_SIGNATURE_ALGORITHMS,
                     &quot;DSA+SHA256:rsa_pss_pss_sha256&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>OpenSSL support added in 8.14.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 8.14.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a></b>(3), <b>CURLOPT_SSL_EC_CURVES</b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>

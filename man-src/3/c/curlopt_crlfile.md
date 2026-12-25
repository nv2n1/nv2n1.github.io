---
title: "curlopt_crlfile(3)"
name: "curlopt_crlfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_crlfile/"
description: "curlopt_crlfile – Certificate Revocation List file"
---

<p>CURLOPT_CRLFILE – Certificate Revocation List file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CRLFILE, char *file);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer to a null-terminated string naming a <i>file</i> with the concatenation of CRL (in PEM format) to use in the certificate validation that occurs during the SSL exchange.</p>
<p>When curl is built to use GnuTLS, there is no way to influence the use of CRL passed to help in the verification process.</p>
<p>When libcurl is built with OpenSSL support, X509_V_FLAG_CRL_CHECK and X509_V_FLAG_CRL_CHECK_ALL are both set, requiring CRL check against all the elements of the certificate chain if a CRL file is passed. Also note that <i><a href="/docs/linux/man/3-curlopt_crlfile/">CURLOPT_CRLFILE</a>(3)</i> implies <b>CURLSSLOPT_NO_PARTIALCHAIN</b> (see <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>) since curl 7.71.0 due to an OpenSSL bug.</p>
<p>This option makes sense only when used in combination with the <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i> option.</p>
<p>A specific error code (<i>CURLE_SSL_CRL_BADFILE</i>) is defined with the option. It is returned when the SSL exchange fails because the CRL file cannot be loaded. A failure in certificate verification due to a revocation information found in the CRL does not trigger this specific error.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Rustls and mbedTLS</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_CRLFILE, &quot;/etc/certs/crl.pem&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_CRLFILE</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

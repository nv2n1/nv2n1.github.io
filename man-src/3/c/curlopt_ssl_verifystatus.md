---
title: "CURLOPT_SSL_VERIFYSTATUS(3)"
name: "curlopt_ssl_verifystatus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_verifystatus/"
description: "CURLOPT_SSL_VERIFYSTATUS – verify the certificate's status"
---

<p>CURLOPT_SSL_VERIFYSTATUS – verify the certificate's status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_VERIFYSTATUS, long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter set to 1 to enable or 0 to disable.</p>
<p>This option determines whether libcurl verifies the status of the server cert using the &quot;Certificate Status Request&quot; TLS extension (aka. OCSP stapling).</p>
<p>Note that if this option is enabled but the server does not support the TLS extension, the verification fails.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS and OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* ask for OCSP stapling */
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYSTATUS, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.41.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

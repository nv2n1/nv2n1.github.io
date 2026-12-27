---
title: "CURLOPT_DOH_SSL_VERIFYSTATUS(3)"
name: "curlopt_doh_ssl_verifystatus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_doh_ssl_verifystatus/"
description: "CURLOPT_DOH_SSL_VERIFYSTATUS – verify the DoH SSL certificate's status"
---

<p>CURLOPT_DOH_SSL_VERIFYSTATUS – verify the DoH SSL certificate's status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DOH_SSL_VERIFYSTATUS,
                          long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter set to 1 to enable or 0 to disable.</p>
<p>This option determines whether libcurl verifies the status of the DoH (DNS-over-HTTPS) server cert using the &quot;Certificate Status Request&quot; TLS extension (aka. OCSP stapling).</p>
<p>This option is the DoH equivalent of <i>CURLOPT_SSL_VERIFYSTATUS(3)</i> and only affects requests to the DoH server.</p>
<p>If this option is enabled and the server does not support the TLS extension, the verification fails.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS and OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_DOH_URL,
                     &quot;https://cloudflare-dns.com/dns-query&quot;);
    /* Ask for OCSP stapling when verifying the DoH server */
    curl_easy_setopt(curl, CURLOPT_DOH_SSL_VERIFYSTATUS, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.76.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_DOH_SSL_VERIFYHOST</b>(3), <b>CURLOPT_DOH_SSL_VERIFYPEER</b>(3), <b>CURLOPT_SSL_VERIFYSTATUS</b>(3)</p>

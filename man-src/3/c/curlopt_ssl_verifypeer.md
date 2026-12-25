---
title: "curlopt_ssl_verifypeer(3)"
name: "curlopt_ssl_verifypeer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_verifypeer/"
description: "curlopt_ssl_verifypeer – verify the peer's SSL certificate"
---

<p>CURLOPT_SSL_VERIFYPEER – verify the peer's SSL certificate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_VERIFYPEER, long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter to enable or disable.</p>
<p>This option determines whether curl verifies the authenticity of the peer's certificate. A value of 1 means curl verifies; 0 (zero) means it does not.</p>
<p>When negotiating a TLS or SSL connection, the server sends a certificate indicating its identity. curl verifies whether the certificate is authentic, i.e. that you can trust that the server is who the certificate says it is. This trust is based on a chain of digital signatures, rooted in certification authority (CA) certificates you supply. curl uses a default bundle of CA certificates (the path for that is determined at build time) and you can specify alternate certificates with the <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i> option or the <i><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a>(3)</i> option.</p>
<p>When <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i> is enabled, and the verification fails to prove that the certificate is signed by a CA, the connection fails.</p>
<p>When this option is disabled (set to zero), the CA certificates are not loaded and the peer certificate verification is skipped.</p>
<p>Authenticating the certificate is not enough to be sure about the server. You typically also want to ensure that the server is the server you mean to be talking to. Use <i><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a>(3)</i> for that. The check that the host name in the certificate is valid for the hostname you are connecting to is done independently of the <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i> option.</p>
<p><b>WARNING:</b> disabling verification of the certificate allows bad guys to man-in-the-middle the communication without you knowing it. Disabling verification makes the communication insecure. Having encryption on a transfer is not enough as you cannot be sure that you are communicating with the correct end-point.</p>
<p>When libcurl uses secure protocols it trusts responses and allows for example HSTS and Alt-Svc information to be stored and used subsequently. Disabling certificate verification can make libcurl trust and use such information from malicious servers.</p> <h2>DEFAULT</h2>
<p>1 - enabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Set the default value: strict certificate check please */
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYPEER, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CAINFO</b>(3), <b>CURLINFO_CAPATH</b>(3), <b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYPEER</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3)</p>

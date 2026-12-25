---
title: "curlopt_ssl_verifyhost(3)"
name: "curlopt_ssl_verifyhost"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_verifyhost/"
description: "curlopt_ssl_verifyhost – verify the certificate's name against host"
---

<p>CURLOPT_SSL_VERIFYHOST – verify the certificate's name against host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_VERIFYHOST, long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 2L to make libcurl verify the host in the server's TLS certificate.</p>
<p>When negotiating a TLS connection, the server sends a certificate indicating its identity.</p>
<p>When <i><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a>(3)</i> is set to 1 or 2, the server certificate must indicate that it was made for the hostname or address curl connects to, or the connection fails. The certificate has to have the same name as is used in the URL you operate against.</p>
<p>curl considers the server the intended one when the Common Name field or a Subject Alternate Name field in the certificate matches the hostname in the URL to which you told curl to connect.</p>
<p>When the <i>verify</i> value is 0, the connection succeeds regardless of the names in the certificate. Use that ability with caution.</p>
<p>This option controls checking the server's certificate's claimed identity. The separate <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i> options enables/disables verification that the certificate is signed by a trusted Certificate Authority.</p>
<p><b>WARNING:</b> disabling verification of the certificate allows bad guys to man-in-the-middle the communication without you knowing it. Disabling verification makes the communication insecure. Having encryption on a transfer is not enough as you cannot be sure that you are communicating with the correct end-point.</p>
<p>When libcurl uses secure protocols it trusts responses and allows for example HSTS and Alt-Svc information to be stored and used subsequently. Disabling certificate verification can make libcurl trust and use such information from malicious servers.</p> <h2>MATCHING</h2>
<p>A certificate can have the name as a wildcard. The only asterisk (<i>*</i>) must then be the left-most character and it must be followed by a period. The wildcard must further contain more than one period as it cannot be set for a top-level domain.</p>
<p>A certificate can be set for a numerical IP address (IPv4 or IPv6), but then it should be a Subject Alternate Name kind and its type should correctly identify the field as an IP address.</p> <h2>DEFAULT</h2>
<p>2</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Set the default value: strict name check please */
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYHOST, 2L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.8.1</p> <h2>HISTORY</h2>
<p>In 7.28.0 and earlier: the value 1 was treated as a debug option of some sorts, not supported anymore due to frequently leading to programmer mistakes.</p>
<p>From 7.28.1 to 7.65.3: setting it to 1 made <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> return an error and leaving the flag untouched.</p>
<p>From 7.66.0: libcurl treats 1 and 2 to this option the same.</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_DOH_SSL_VERIFYHOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_pinnedpublickey/">CURLOPT_PINNEDPUBLICKEY</a></b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

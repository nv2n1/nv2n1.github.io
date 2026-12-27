---
title: "CURLOPT_DOH_SSL_VERIFYHOST(3)"
name: "curlopt_doh_ssl_verifyhost"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_doh_ssl_verifyhost/"
description: "CURLOPT_DOH_SSL_VERIFYHOST – verify the hostname in the DoH SSL certificate"
---

<p>CURLOPT_DOH_SSL_VERIFYHOST – verify the hostname in the DoH SSL certificate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DOH_SSL_VERIFYHOST,
                          long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 2L as asking curl to <i>verify</i> the DoH (DNS-over-HTTPS) server's certificate name fields against the hostname.</p>
<p>This option is the DoH equivalent of <i><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a>(3)</i> and only affects requests to the DoH server.</p>
<p>When <i>CURLOPT_DOH_SSL_VERIFYHOST(3)</i> is 2, the SSL certificate provided by the DoH server must indicate that the server name is the same as the server name to which you meant to connect to, or the connection fails.</p>
<p>curl considers the DoH server the intended one when the Common Name field or a Subject Alternate Name field in the certificate matches the hostname in the DoH URL to which you told curl to connect.</p>
<p>When the <i>verify</i> value is set to 1L it is treated the same as 2L. However for consistency with the other <i>VERIFYHOST</i> options we suggest use 2 and not 1.</p>
<p>When the <i>verify</i> value is set to 0L, the connection succeeds regardless of the names used in the certificate. Use that ability with caution.</p>
<p>See also <i>CURLOPT_DOH_SSL_VERIFYPEER(3)</i> to verify the digital signature of the DoH server certificate.</p> <h2>DEFAULT</h2>
<p>2</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_DOH_URL,
                     &quot;https://cloudflare-dns.com/dns-query&quot;);
    /* Disable hostname verification of the DoH server */
    curl_easy_setopt(curl, CURLOPT_DOH_SSL_VERIFYHOST, 0L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.76.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_DOH_SSL_VERIFYPEER</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYPEER</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

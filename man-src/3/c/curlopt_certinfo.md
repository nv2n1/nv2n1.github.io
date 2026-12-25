---
title: "curlopt_certinfo(3)"
name: "curlopt_certinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_certinfo/"
description: "curlopt_certinfo – request SSL certificate information"
---

<p>CURLOPT_CERTINFO – request SSL certificate information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CERTINFO, long certinfo);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 1 to enable libcurl's certificate chain info gatherer. With this enabled, libcurl extracts lots of information and data about the certificates in the certificate chain used in the SSL connection. This data may then be retrieved after a transfer using <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> and its option <i>CURLINFO_CERTINFO(3)</i>.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Rustls and Schannel</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://www.example.com/&quot;);
    /* connect to any HTTPS site, trusted or not */
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYPEER, 0L);
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYHOST, 0L);
    curl_easy_setopt(curl, CURLOPT_CERTINFO, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      struct curl_certinfo *ci;
      result = curl_easy_getinfo(curl, CURLINFO_CERTINFO, &amp;ci);
      if(result == CURLE_OK) {
        int i;
        printf(&quot;%d certs!\n&quot;, ci-&gt;num_of_certs);
        for(i = 0; i &lt; ci-&gt;num_of_certs; i++) {
          struct curl_slist *slist;
          for(slist = ci-&gt;certinfo[i]; slist; slist = slist-&gt;next)
            printf(&quot;%s\n&quot;, slist-&gt;data);
        }
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Schannel support added in 7.50.0. mbedTLS support added in 8.9.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CAINFO</b>(3), <b>CURLINFO_CAPATH</b>(3), <b>CURLINFO_CERTINFO</b>(3), <b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

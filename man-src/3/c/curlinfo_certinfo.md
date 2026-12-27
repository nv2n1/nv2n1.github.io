---
title: "CURLINFO_CERTINFO(3)"
name: "curlinfo_certinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_certinfo/"
description: "CURLINFO_CERTINFO – TLS certificate chain"
---

<p>CURLINFO_CERTINFO – TLS certificate chain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_CERTINFO,
                           struct curl_certinfo **chainp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>struct curl_certinfo </i>* and it is set to point to a struct that holds info about the server's certificate chain, assuming you had <i><a href="/docs/linux/man/3-curlopt_certinfo/">CURLOPT_CERTINFO</a>(3)</i> enabled when the request was made.</p>

<pre>struct curl_certinfo {
  int num_of_certs;
  struct curl_slist **certinfo;
};</pre>
<p>The <i>certinfo</i> struct member is an array of linked lists of certificate information. The <i>num_of_certs</i> struct member is the number of certificates which is the number of elements in the array. Each certificate's list has items with textual information in the format &quot;name:content&quot; such as &quot;Subject:Foo&quot;, &quot;Issuer:Bar&quot;, etc. The items in each list varies depending on the SSL backend and the certificate.</p> <h2>PROTOCOLS</h2>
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
      int i;
      struct curl_certinfo *ci;
      result = curl_easy_getinfo(curl, CURLINFO_CERTINFO, &amp;ci);
      if(result == CURLE_OK) {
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
}</pre>
<p>See also the <i>certinfo.c</i> example.</p> <h2>HISTORY</h2>
<p>GnuTLS support added in 7.42.0. Schannel support added in 7.50.0. mbedTLS support added in 8.9.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CAPATH</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

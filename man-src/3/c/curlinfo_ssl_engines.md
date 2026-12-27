---
title: "CURLINFO_SSL_ENGINES(3)"
name: "curlinfo_ssl_engines"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_ssl_engines/"
description: "CURLINFO_SSL_ENGINES – an slist of OpenSSL crypto-engines"
---

<p>CURLINFO_SSL_ENGINES – an slist of OpenSSL crypto-engines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_SSL_ENGINES,
                           struct curl_slist **engine_list);</code></pre><h2>DESCRIPTION</h2>
<p>Pass the address of a 'struct curl_slist *' to receive a linked-list of OpenSSL crypto-engines supported. Note that engines are normally implemented in separate dynamic libraries. Hence not all the returned engines may be available at runtime. <b>NOTE:</b> you must call <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> on the list pointer once you are done with it, as libcurl does not free this data for you.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_slist *engines;
    result = curl_easy_getinfo(curl, CURLINFO_SSL_ENGINES, &amp;engines);
    if((result == CURLE_OK) &amp;&amp; engines) {
      /* we have a list, free it when done using it */
      curl_slist_free_all(engines);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>

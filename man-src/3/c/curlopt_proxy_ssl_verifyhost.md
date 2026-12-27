---
title: "CURLOPT_PROXY_SSL_VERIFYHOST(3)"
name: "curlopt_proxy_ssl_verifyhost"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_ssl_verifyhost/"
description: "CURLOPT_PROXY_SSL_VERIFYHOST – verify the proxy certificate's name against host"
---

<p>CURLOPT_PROXY_SSL_VERIFYHOST – verify the proxy certificate's name against host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_SSL_VERIFYHOST,
                          long verify);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 2L as asking curl to <i>verify</i> in the HTTPS proxy's certificate name fields against the proxy name.</p>
<p>This option determines whether libcurl verifies that the proxy cert contains the correct name for the name it is known as.</p>
<p>When <i>CURLOPT_PROXY_SSL_VERIFYHOST(3)</i> is 2, the proxy certificate must indicate that the server is the proxy to which you meant to connect to, or the connection fails.</p>
<p>curl considers the proxy the intended one when the Common Name field or a Subject Alternate Name field in the certificate matches the hostname in the proxy string which you told curl to use.</p>
<p>If <i>verify</i> value is set to 1:</p>
<p>In 7.28.0 and earlier: treated as a debug option of some sorts, not supported anymore due to frequently leading to programmer mistakes.</p>
<p>From 7.28.1 to 7.65.3: setting it to 1 made <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> return an error and leaving the flag untouched.</p>
<p>From 7.66.0: treats 1 and 2 the same.</p>
<p>When the <i>verify</i> value is 0L, the connection succeeds regardless of the names used in the certificate. Use that ability with caution.</p>
<p>See also <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> to verify the digital signature of the proxy certificate.</p> <h2>DEFAULT</h2>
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
    curl_easy_setopt(curl, CURLOPT_PROXY_SSL_VERIFYHOST, 2L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_PROXY_CAINFO</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYPEER</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

---
title: "CURLOPT_PROXY_SSLCERT(3)"
name: "curlopt_proxy_sslcert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_sslcert/"
description: "CURLOPT_PROXY_SSLCERT – HTTPS proxy client certificate"
---

<p>CURLOPT_PROXY_SSLCERT – HTTPS proxy client certificate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_SSLCERT, char *cert);</code></pre><h2>DESCRIPTION</h2>
<p>This option is for connecting to an HTTPS proxy, not an HTTPS server.</p>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the filename of your client certificate used to connect to the HTTPS proxy. The default format &quot;PEM&quot;, and can be changed with <i>CURLOPT_PROXY_SSLCERTTYPE(3)</i>.</p>
<p>When using a client certificate, you most likely also need to provide a private key with <i>CURLOPT_PROXY_SSLKEY(3)</i>.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_SSLCERT, &quot;client.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_SSLKEY, &quot;key.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_SSLCERTTYPE</b>(3), <b>CURLOPT_PROXY_SSLKEY</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a></b>(3)</p>

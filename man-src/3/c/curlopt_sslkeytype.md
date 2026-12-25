---
title: "curlopt_sslkeytype(3)"
name: "curlopt_sslkeytype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslkeytype/"
description: "curlopt_sslkeytype – type of the private key file"
---

<p>CURLOPT_SSLKEYTYPE – type of the private key file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLKEYTYPE, char *type);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the format of your private key. Supported formats are &quot;PEM&quot;, &quot;DER&quot;, &quot;ENG&quot; and &quot;PROV&quot;.</p>
<p>The format &quot;ENG&quot; enables you to load the private key from a crypto engine. In this case <i><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a>(3)</i> is used as an identifier passed to the engine. You have to set the crypto engine with <i><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a>(3)</i>.</p>
<p>The format &quot;PROV&quot; enables you to load the private key from a crypto provider (Added in 8.12.0). In this case <i><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a>(3)</i> is used as an identifier passed to the provider.</p>
<p>The &quot;DER&quot; format does not work with OpenSSL.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore to internal default.</p> <h2>DEFAULT</h2>
<p>&quot;PEM&quot;</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERT, &quot;client.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLKEY, &quot;key.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLKEYTYPE, &quot;PEM&quot;);
    curl_easy_setopt(curl, CURLOPT_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_SSLKEYTYPE</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>

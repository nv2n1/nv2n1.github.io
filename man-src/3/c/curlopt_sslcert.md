---
title: "curlopt_sslcert(3)"
name: "curlopt_sslcert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslcert/"
description: "curlopt_sslcert – SSL client certificate"
---

<p>CURLOPT_SSLCERT – SSL client certificate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLCERT, char *cert);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string should be the filename of your client certificate. The default format is <i>PEM</i> but can be changed with <i><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a>(3)</i>.</p>
<p>(Schannel) Client certificates can be specified by a path expression to a certificate store. (You can import <i>PFX</i> to a store first). You can use &quot;&lt;store location&gt;\&lt;store name&gt;\&lt;thumbprint&gt;&quot; to refer to a certificate in the system certificates store, for example, <b>&quot;CurrentUser\MY\934a7ac6f8a5d5&quot;</b>. The thumbprint is usually a SHA-1 hex string which you can see in certificate details. Following store locations are supported: <b>CurrentUser</b>, <b>LocalMachine</b>, <b>CurrentService</b>, <b>Services</b>, <b>CurrentUserGroupPolicy</b>, <b>LocalMachineGroupPolicy</b>, <b>LocalMachineEnterprise</b>. Schannel also support P12 certificate file, with the string <i>P12</i> specified with <i><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a>(3)</i>.</p>
<p>When using a client certificate, you most likely also need to provide a private key with <i><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a>(3)</i>.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERT, &quot;client.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLKEY, &quot;key.pem&quot;);
    curl_easy_setopt(curl, CURLOPT_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_keypasswd/">CURLOPT_KEYPASSWD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>

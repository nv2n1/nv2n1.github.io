---
title: "CURLOPT_PROXY_KEYPASSWD(3)"
name: "curlopt_proxy_keypasswd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_keypasswd/"
description: "CURLOPT_PROXY_KEYPASSWD – passphrase for the proxy private key"
---

<p>CURLOPT_PROXY_KEYPASSWD – passphrase for the proxy private key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_KEYPASSWD, char *pwd);</code></pre><h2>DESCRIPTION</h2>
<p>This option is for connecting to an HTTPS proxy, not an HTTPS server.</p>
<p>Pass a pointer to a null-terminated string as parameter. It is used as the password required to use the <i>CURLOPT_PROXY_SSLKEY(3)</i> private key. You never need a passphrase to load a certificate but you need one to load your private key.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example:443&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_KEYPASSWD, &quot;superman&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_keypasswd/">CURLOPT_KEYPASSWD</a></b>(3), <b>CURLOPT_PROXY_SSLKEY</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_private_keyfile/">CURLOPT_SSH_PRIVATE_KEYFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>

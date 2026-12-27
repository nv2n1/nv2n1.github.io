---
title: "CURLOPT_PROXY_CAINFO(3)"
name: "curlopt_proxy_cainfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_cainfo/"
description: "CURLOPT_PROXY_CAINFO – path to proxy Certificate Authority (CA) bundle"
---

<p>CURLOPT_PROXY_CAINFO – path to proxy Certificate Authority (CA) bundle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_CAINFO, char *path);</code></pre><h2>DESCRIPTION</h2>
<p>This option is for connecting to an HTTPS proxy, not an HTTPS server.</p>
<p>Pass a char pointer to a null-terminated string naming a file holding one or more certificates to verify the HTTPS proxy with.</p>
<p>If <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> is zero and you avoid verifying the server's certificate, <i>CURLOPT_PROXY_CAINFO(3)</i> need not even indicate an accessible file.</p>
<p>This option is by default set to the system path where libcurl's CA certificate bundle is assumed to be stored, as established at build time.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again and switches back to internal default.</p>
<p>The default value for this can be figured out with <i>CURLINFO_CAINFO(3)</i>.</p> <h2>DEFAULT</h2>
<p>Built-in system specific</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* using an HTTPS proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example:443&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_CAINFO, &quot;/etc/certs/cabundle.pem&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>For TLS backends that do not support certificate files, the <i>CURLOPT_PROXY_CAINFO(3)</i> option is ignored. Refer to https://curl.se/docs/ssl-compared.html</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_CAINFO_BLOB</b>(3), <b><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a></b>(3), <b>CURLOPT_PROXY_CAINFO_BLOB</b>(3), <b>CURLOPT_PROXY_CAPATH</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYPEER</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>

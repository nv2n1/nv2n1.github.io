---
title: "CURLOPT_PROXY_CAPATH(3)"
name: "curlopt_proxy_capath"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_capath/"
description: "CURLOPT_PROXY_CAPATH – directory holding HTTPS proxy CA certificates"
---

<p>CURLOPT_PROXY_CAPATH – directory holding HTTPS proxy CA certificates</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_CAPATH, char *capath);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer to a null-terminated string naming a directory holding multiple CA certificates to verify the HTTPS proxy with. If libcurl is built against OpenSSL, the certificate directory must be prepared using the OpenSSL <b>c_rehash</b> utility. This makes sense only when <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> is enabled (which it is by default).</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again and switch back to internal default.</p>
<p>The default value for this can be figured out with <i>CURLINFO_CAPATH(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL and mbedTLS</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* using an HTTPS proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example:443&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY_CAPATH, &quot;/etc/cert-dir&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK if supported; or an error such as:</p>
<p>CURLE_NOT_BUILT_IN - Not supported by the SSL backend</p>
<p>CURLE_UNKNOWN_OPTION</p>
<p>CURLE_OUT_OF_MEMORY</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b>CURLOPT_PROXY_CAINFO</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>

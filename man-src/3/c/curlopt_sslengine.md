---
title: "curlopt_sslengine(3)"
name: "curlopt_sslengine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslengine/"
description: "curlopt_sslengine – Set SSL engine or provider"
---

<p>CURLOPT_SSLENGINE – Set SSL engine or provider</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLENGINE, char *id);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. It is used as the identifier for the <i>engine</i> or <i>provider</i> you want to use for your private key. OpenSSL 1 had engines, OpenSSL 3 has providers.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>When asking libcurl to use a provider, the application can also optionally provide a <i>property</i>, a set of name value pairs. Such a property can be specified separated from the name with a colon (<i>:</i>).</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>Since curl 8.24.0, the engine and provider initialization is done during transfer setup, making many errors only detected then, not when set using <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLENGINE, &quot;dynamic&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK - Engine found.</p>
<p>CURLE_NOT_BUILT_IN - Option not built in, OpenSSL is not the SSL backend.</p>
<p>CURLE_UNKNOWN_OPTION - Option not recognized.</p>
<p>CURLE_OUT_OF_MEMORY - Insufficient heap space.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SSL_ENGINES</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslengine_default/">CURLOPT_SSLENGINE_DEFAULT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>

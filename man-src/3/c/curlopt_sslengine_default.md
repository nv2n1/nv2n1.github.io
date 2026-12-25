---
title: "curlopt_sslengine_default(3)"
name: "curlopt_sslengine_default"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslengine_default/"
description: "curlopt_sslengine_default – make SSL engine default"
---

<p>CURLOPT_SSLENGINE_DEFAULT – make SSL engine default</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLENGINE_DEFAULT, long val);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 1 to make the already specified crypto engine the default for (asymmetric) crypto operations.</p>
<p>This option has no effect unless set after <i><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>None</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLENGINE, &quot;dynamic&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLENGINE_DEFAULT, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.3</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK - Engine set as default.</p>
<p>CURLE_SSL_ENGINE_SETFAILED - Engine could not be set as default.</p>
<p>CURLE_NOT_BUILT_IN - Option not built in, OpenSSL is not the SSL backend.</p>
<p>CURLE_UNKNOWN_OPTION - Option not recognized.</p>
<p>CURLE_OUT_OF_MEMORY - Insufficient heap space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a></b>(3)</p>

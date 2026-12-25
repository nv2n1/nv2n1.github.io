---
title: "curlopt_sasl_ir(3)"
name: "curlopt_sasl_ir"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sasl_ir/"
description: "curlopt_sasl_ir – send initial response in first packet"
---

<p>CURLOPT_SASL_IR – send initial response in first packet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SASL_IR, long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If the value is 1, curl sends the initial response to the server in the first authentication packet in order to reduce the number of ping pong requests. Only applicable to the following supporting SASL authentication mechanisms:</p>
<p>* Login * Plain * GSSAPI * NTLM * OAuth 2.0</p>
<p>Note: Whilst IMAP supports this option there is no need to explicitly set it, as libcurl can determine the feature itself when the server supports the SASL-IR CAPABILITY.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SASL_IR, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.31.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a></b>(3), <b>CURLOPT_SASL_AUTHZID</b>(3)</p>
